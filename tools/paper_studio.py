#!/usr/bin/env python3
"""
CompoHelper Local Paper Studio (v2.9.0).

Loopback-only (127.0.0.1) browser UI for verifying, fixing wrong pages,
recovering skipped/scanned PDFs, editing metadata, and deleting entries inside
the cumulative tools/output/compo-paper-pack.json without memorizing CLI flags.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import subprocess
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

# Ensure sibling extract_3pic.py is importable regardless of cwd
_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))

import extract_3pic as ex  # noqa: E402


DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8866


def open_local_folder(target_dir: Path) -> None:
    """Open a local folder in the OS file manager."""
    target_dir.mkdir(parents=True, exist_ok=True)
    if sys.platform.startswith("win"):
        os.startfile(str(target_dir))  # type: ignore[attr-defined]
    elif sys.platform == "darwin":
        subprocess.Popen(["open", str(target_dir)])
    else:
        subprocess.Popen(["xdg-open", str(target_dir)])


class StudioSecurityError(ValueError):
    """Raised when a client supplies an invalid or out-of-bounds filename."""


def resolve_safe_pdf(input_dir: Path, filename: str) -> Path:
    """Resolve a bare PDF filename strictly inside input_dir or input_dir/done."""
    if not isinstance(filename, str) or not filename.strip():
        raise StudioSecurityError("Missing PDF filename.")
    name = filename.strip()
    if "/" in name or "\\" in name or ".." in name or "\x00" in name:
        raise StudioSecurityError("Invalid filename (path traversal rejected).")
    if not name.lower().endswith(".pdf"):
        raise StudioSecurityError("Only .pdf files are allowed.")

    base_resolved = input_dir.resolve()
    candidates = [input_dir / name, input_dir / "done" / name]
    for cand in candidates:
        resolved = cand.resolve()
        try:
            resolved.relative_to(base_resolved)
        except ValueError as exc:
            raise StudioSecurityError("Path escapes input directory.") from exc
        if resolved.is_file():
            return resolved
    raise FileNotFoundError(f"PDF not found in input folder: {name}")


def _pdf_page_count(pdf_path: Path) -> int:
    import pymupdf as fitz

    doc = fitz.open(pdf_path)
    try:
        return len(doc)
    finally:
        doc.close()


def render_pdf_thumbnail_webp(pdf_path: Path, page_1based: int, max_width: int = 320, dpi: int = 72) -> bytes:
    """Render a lightweight WebP thumbnail of a 1-based PDF page."""
    import pymupdf as fitz
    from PIL import Image

    doc = fitz.open(pdf_path)
    try:
        page_count = len(doc)
        if not (1 <= page_1based <= page_count):
            raise ValueError(f"Page {page_1based} out of range (1..{page_count}).")
        pix = doc[page_1based - 1].get_pixmap(dpi=dpi, alpha=False)
        img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        if img.width > max_width:
            ratio = max_width / float(img.width)
            img = img.resize((max_width, max(1, int(img.height * ratio))), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        img.save(buf, format="WEBP", quality=70, method=4)
        return buf.getvalue()
    finally:
        doc.close()


def _index_local_pdfs(input_dir: Path) -> dict[str, dict[str, Any]]:
    """Index PDFs in input_dir and input_dir/done by deterministic paper ID."""
    found: dict[str, dict[str, Any]] = {}
    if not input_dir.exists():
        return found

    done_dir = input_dir / "done"
    if done_dir.exists() and done_dir.is_dir():
        for pdf_path in sorted(done_dir.glob("*.pdf")):
            pid = ex.make_paper_id(pdf_path)
            try:
                pages = _pdf_page_count(pdf_path)
            except Exception:
                pages = 0
            found[pid] = {
                "filename": pdf_path.name,
                "path": pdf_path,
                "pageCount": pages,
                "inDone": True,
            }

    for pdf_path in sorted(input_dir.glob("*.pdf")):
        pid = ex.make_paper_id(pdf_path)
        try:
            pages = _pdf_page_count(pdf_path)
        except Exception:
            pages = 0
        found[pid] = {
            "filename": pdf_path.name,
            "path": pdf_path,
            "pageCount": pages,
            "inDone": False,
        }
    return found


def run_auto_extract(
    input_dir: Path,
    output_path: Path,
    skip_reasons: dict[str, str],
    crop_mode: str = "auto",
    max_width: int = 1000,
    quality: int = 75,
    max_kb: int = 180,
    dpi: int = 150,
) -> dict[str, Any]:
    """Cumulatively auto-extract new PDFs from input_dir without overwriting existing pack entries."""
    import pymupdf as fitz
    from PIL import Image

    merged = ex.load_pack_papers(output_path)
    pdf_files = sorted(input_dir.glob("*.pdf")) if input_dir.exists() else []

    added = 0
    kept = 0
    skipped = 0

    for pdf_path in pdf_files:
        pid = ex.make_paper_id(pdf_path)
        if pid in merged:
            kept += 1
            skip_reasons.pop(pdf_path.name, None)
            continue

        doc = fitz.open(pdf_path)
        try:
            page_count = len(doc)
            if page_count == 0:
                skip_reasons[pdf_path.name] = "empty PDF"
                skipped += 1
                continue

            chosen_idx: int | None = None
            chosen_text = ""
            title_override = ""

            sg_match = ex.find_sgtestpaper_prompt_page(doc)
            if sg_match is not None:
                chosen_idx, title_override = sg_match
                chosen_text = doc[chosen_idx].get_text("text") or ""
            else:
                best_score = -999
                best_idx = 0
                best_text = ""
                total_chars = 0
                for idx in range(page_count):
                    txt = doc[idx].get_text("text") or ""
                    total_chars += len(txt.strip())
                    sc = ex.score_continuous_writing_page(txt)
                    if sc > best_score:
                        best_score = sc
                        best_idx = idx
                        best_text = txt

                if best_score < 4:
                    reason = (
                        "scanned / no selectable text"
                        if total_chars < 40
                        else f"could not detect 3-pic page (score {best_score})"
                    )
                    skip_reasons[pdf_path.name] = reason
                    skipped += 1
                    continue
                chosen_idx = best_idx
                chosen_text = best_text

            paper, _ = ex._render_and_store_page(
                doc, Image, pdf_path, chosen_idx, chosen_text, title_override,
                crop_mode, max_width, quality, max_kb, dpi,
            )
            merged[paper["id"]] = paper
            skip_reasons.pop(pdf_path.name, None)
            added += 1
        except Exception as exc:
            skip_reasons[pdf_path.name] = f"error: {exc}"
            skipped += 1
        finally:
            doc.close()

    if added > 0 or not output_path.exists():
        ex.save_pack_papers(output_path, merged)

    return {"added": added, "kept": kept, "skipped": skipped}


def build_state(input_dir: Path, output_path: Path, skip_reasons: dict[str, str]) -> dict[str, Any]:
    """Build JSON state payload for the Paper Studio UI."""
    merged = ex.load_pack_papers(output_path)
    pdf_index = _index_local_pdfs(input_dir)

    papers_out: list[dict[str, Any]] = []
    for pid, p in merged.items():
        info = pdf_index.get(pid)
        entry = dict(p)
        entry["sourceFile"] = info["filename"] if info else (p.get("source_filename") or "")
        entry["sourceInDone"] = bool(info["inDone"]) if info else False
        entry["pageCount"] = int(info["pageCount"]) if info else 0
        papers_out.append(entry)

    pending_out: list[dict[str, Any]] = []
    if input_dir.exists():
        for pdf_path in sorted(input_dir.glob("*.pdf")):
            pid = ex.make_paper_id(pdf_path)
            if pid in merged:
                continue
            info = pdf_index.get(pid)
            pending_out.append(
                {
                    "filename": pdf_path.name,
                    "reason": skip_reasons.get(pdf_path.name, "needs page selection"),
                    "pageCount": int(info["pageCount"]) if info else 0,
                }
            )

    return {
        "inputDir": str(input_dir.resolve()),
        "outputPath": str(output_path.resolve()),
        "papers": papers_out,
        "pending": pending_out,
    }


STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CompoHelper Paper Studio</title>
<style>
  :root {
    --bg: #0f172a;
    --surface: #1e293b;
    --card: #162032;
    --border: #334155;
    --text: #f1f5f9;
    --muted: #94a3b8;
    --primary: #3b82f6;
    --primary-light: #93c5fd;
    --amber: #f59e0b;
    --amber-bg: rgba(245, 158, 11, 0.12);
    --amber-border: rgba(245, 158, 11, 0.45);
    --green: #10b981;
    --red: #ef4444;
    --radius: 12px;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.45;
  }
  .wrap { max-width: 1180px; margin: 0 auto; padding: 1.25rem; }
  header {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    padding-bottom: 1rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 1.25rem;
  }
  h1 { margin: 0; font-size: 1.35rem; letter-spacing: -0.01em; }
  .sub { color: var(--muted); font-size: 0.85rem; margin-top: 0.2rem; }
  .pill {
    display: inline-block;
    padding: 0.18rem 0.55rem;
    border-radius: 999px;
    font-size: 0.75rem;
    font-weight: 700;
    background: rgba(59, 130, 246, 0.18);
    color: var(--primary-light);
    border: 1px solid rgba(59, 130, 246, 0.35);
  }
  .pill-amber {
    background: var(--amber-bg);
    color: #fcd34d;
    border-color: var(--amber-border);
  }
  .pill-green {
    background: rgba(16, 185, 129, 0.16);
    color: #6ee7b7;
    border-color: rgba(16, 185, 129, 0.4);
  }
  .btn {
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--text);
    border-radius: 8px;
    padding: 0.5rem 0.85rem;
    font-size: 0.85rem;
    font-weight: 600;
    cursor: pointer;
    transition: opacity 0.15s, border-color 0.15s;
  }
  .btn:hover:not(:disabled) { border-color: var(--primary-light); }
  .btn:disabled { opacity: 0.55; cursor: not-allowed; }
  .btn-primary { background: var(--primary); border-color: var(--primary); color: #fff; }
  .btn-green { background: #059669; border-color: #059669; color: #fff; }
  .btn-danger { background: rgba(239, 68, 68, 0.15); border-color: rgba(239, 68, 68, 0.45); color: #fca5a5; }
  .btn-sm { padding: 0.35rem 0.65rem; font-size: 0.78rem; }
  .actions { display: flex; flex-wrap: wrap; gap: 0.5rem; align-items: center; }
  .path-bar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.6rem;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 0.7rem 0.9rem;
    margin-bottom: 1.25rem;
    font-size: 0.82rem;
  }
  .path-bar code { color: var(--primary-light); word-break: break-all; }
  section { margin-bottom: 1.75rem; }
  h2 { font-size: 1.05rem; margin: 0 0 0.75rem; display: flex; align-items: center; gap: 0.5rem; }
  .pending-box {
    background: var(--amber-bg);
    border: 1px solid var(--amber-border);
    border-radius: var(--radius);
    padding: 1rem;
    margin-bottom: 0.9rem;
  }
  .pending-head {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.6rem;
  }
  .thumb-strip {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(120px, 1fr));
    gap: 0.65rem;
    margin-top: 0.65rem;
  }
  .thumb-btn {
    background: var(--card);
    border: 2px solid var(--border);
    border-radius: 8px;
    padding: 0.3rem;
    cursor: pointer;
    color: var(--text);
    text-align: center;
    transition: border-color 0.15s, transform 0.1s;
  }
  .thumb-btn:hover { border-color: var(--primary-light); transform: translateY(-1px); }
  .thumb-btn.current { border-color: var(--green); }
  .thumb-btn img {
    width: 100%;
    height: 155px;
    object-fit: contain;
    background: #fff;
    border-radius: 5px;
    display: block;
  }
  .thumb-btn span { display: block; font-size: 0.75rem; font-weight: 700; margin-top: 0.25rem; }
  .grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(330px, 1fr));
    gap: 1rem;
  }
  .card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 0.9rem;
    display: flex;
    flex-direction: column;
    gap: 0.65rem;
  }
  .card-preview {
    width: 100%;
    height: 280px;
    object-fit: contain;
    background: #fff;
    border-radius: 8px;
    cursor: zoom-in;
    border: 1px solid var(--border);
  }
  .meta-row { display: grid; grid-template-columns: 1fr 78px; gap: 0.45rem; }
  input[type="text"], input[type="number"] {
    width: 100%;
    background: var(--bg);
    border: 1px solid var(--border);
    color: var(--text);
    border-radius: 6px;
    padding: 0.4rem 0.55rem;
    font-size: 0.84rem;
  }
  input:focus { outline: none; border-color: var(--primary); }
  label.fld { display: block; font-size: 0.72rem; color: var(--muted); margin-bottom: 0.15rem; }
  .card-foot { display: flex; flex-wrap: wrap; gap: 0.4rem; justify-content: space-between; align-items: center; }
  .crop-toggle { display: inline-flex; align-items: center; gap: 0.35rem; font-size: 0.78rem; color: var(--muted); }
  .empty {
    background: var(--surface);
    border: 1px dashed var(--border);
    border-radius: var(--radius);
    padding: 1.5rem;
    text-align: center;
    color: var(--muted);
  }
  #toast {
    position: fixed;
    bottom: 1.25rem;
    right: 1.25rem;
    background: #1e293b;
    border: 1px solid var(--primary);
    color: var(--text);
    padding: 0.65rem 1rem;
    border-radius: 8px;
    font-size: 0.85rem;
    font-weight: 600;
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.45);
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.2s;
    z-index: 90;
  }
  #toast.show { opacity: 1; }
  #toast.err { border-color: var(--red); color: #fecaca; }
  #lightbox {
    position: fixed;
    inset: 0;
    background: rgba(2, 6, 23, 0.92);
    display: none;
    align-items: center;
    justify-content: center;
    padding: 1rem;
    z-index: 100;
  }
  #lightbox.open { display: flex; }
  #lightbox img { max-width: 96vw; max-height: 92vh; background: #fff; border-radius: 8px; }
  #lightbox-close { position: fixed; top: 1rem; right: 1rem; }
  .closed-banner {
    background: rgba(16, 185, 129, 0.14);
    border: 1px solid rgba(16, 185, 129, 0.45);
    border-radius: var(--radius);
    padding: 2rem;
    text-align: center;
    margin-top: 2rem;
  }
</style>
</head>
<body>
<div class="wrap" id="app">
  <header>
    <div>
      <h1>📄 CompoHelper Paper Studio <span class="pill" id="count-verified">0 verified</span> <span class="pill pill-amber" id="count-pending" style="display:none;">0 need page</span></h1>
      <div class="sub">Local-only 127.0.0.1 extractor &amp; verifier. Source PDFs are never deleted or uploaded.</div>
    </div>
    <div class="actions">
      <button type="button" class="btn btn-primary" id="btn-scan">🔄 Scan tools\input\ for New PDFs</button>
      <button type="button" class="btn btn-green" id="btn-shutdown">🛑 Done / Close Studio</button>
    </div>
  </header>

  <div class="path-bar">
    <div>
      <span style="color:var(--muted);">Pack JSON:</span> <code id="output-path">loading...</code>
    </div>
    <div class="actions">
      <button type="button" class="btn btn-sm" data-action="open-folder" data-target="input">📂 Open tools\input\</button>
      <button type="button" class="btn btn-sm" data-action="open-folder" data-target="output">📂 Open tools\output\</button>
      <button type="button" class="btn btn-sm" id="btn-copy-path">📋 Copy Path</button>
    </div>
  </div>

  <section id="sec-pending" style="display:none;">
    <h2>⚠️ Needs Page Selection <span class="sub" style="font-weight:400;">Click the 3-picture Continuous Writing page thumbnail below</span></h2>
    <div id="pending-list"></div>
  </section>

  <section>
    <h2>✅ Verified Papers <span class="sub" style="font-weight:400;">Click any image to zoom full-size</span></h2>
    <div id="papers-grid" class="grid"></div>
  </section>
</div>

<div id="lightbox" role="dialog" aria-modal="true">
  <button type="button" class="btn btn-sm" id="lightbox-close">✕ Close (Esc)</button>
  <img id="lightbox-img" alt="Full-size 3-picture prompt preview">
</div>
<div id="toast"></div>

<script>
let STUDIO_STATE = { papers: [], pending: [], outputPath: '', inputDir: '' };
const OPEN_PICKERS = new Set();
const CROP_MODES = {};

function esc(s) {
  return String(s ?? '').replace(/[&<>"']/g, ch => (
    { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]
  ));
}

function toast(msg, isErr = false) {
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.className = isErr ? 'show err' : 'show';
  clearTimeout(toast._t);
  toast._t = setTimeout(() => { el.className = ''; }, 2800);
}

async function apiJson(url, opts = {}) {
  const res = await fetch(url, opts);
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.error || ('HTTP ' + res.status));
  return data;
}

function renderThumbStrip(filename, pageCount, currentPage, cropKey) {
  const cropMode = CROP_MODES[cropKey] || 'auto';
  if (!pageCount) {
    return '<div class="sub">No readable pages found in this PDF.</div>';
  }
  const btns = [];
  for (let p = 1; p <= pageCount; p++) {
    const src = `/api/pdf-thumb?file=${encodeURIComponent(filename)}&page=${p}`;
    const cls = p === currentPage ? 'thumb-btn current' : 'thumb-btn';
    btns.push(
      `<button type="button" class="${cls}" data-action="set-page" data-file="${esc(filename)}" data-page="${p}" data-crop-key="${esc(cropKey)}">` +
      `<img loading="lazy" src="${src}" alt="Page ${p}">` +
      `<span>p.${p}${p === currentPage ? ' ✓' : ''}</span>` +
      `</button>`
    );
  }
  return (
    `<div class="crop-toggle" style="margin-top:0.5rem;">` +
      `<label><input type="radio" name="crop-${esc(cropKey)}" value="auto" data-action="crop-mode" data-crop-key="${esc(cropKey)}" ${cropMode === 'auto' ? 'checked' : ''}> Auto Trim</label>` +
      `<label style="margin-left:0.6rem;"><input type="radio" name="crop-${esc(cropKey)}" value="full" data-action="crop-mode" data-crop-key="${esc(cropKey)}" ${cropMode === 'full' ? 'checked' : ''}> Full Page</label>` +
    `</div>` +
    `<div class="thumb-strip">${btns.join('')}</div>`
  );
}

function renderState(state) {
  STUDIO_STATE = state;
  document.getElementById('output-path').textContent = state.outputPath || '';
  document.getElementById('count-verified').textContent = `${state.papers.length} verified`;

  const pendBadge = document.getElementById('count-pending');
  const pendSec = document.getElementById('sec-pending');
  if (state.pending.length > 0) {
    pendBadge.style.display = 'inline-block';
    pendBadge.textContent = `${state.pending.length} need page`;
    pendSec.style.display = 'block';
    document.getElementById('pending-list').innerHTML = state.pending.map(item => {
      const ck = 'pend:' + item.filename;
      return (
        `<div class="pending-box">` +
          `<div class="pending-head">` +
            `<div><strong>${esc(item.filename)}</strong> <span class="pill pill-amber">${esc(item.reason)}</span></div>` +
            `<span class="sub">${item.pageCount} page(s) — click the 3-pic page</span>` +
          `</div>` +
          renderThumbStrip(item.filename, item.pageCount, 0, ck) +
        `</div>`
      );
    }).join('');
  } else {
    pendBadge.style.display = 'none';
    pendSec.style.display = 'none';
  }

  const grid = document.getElementById('papers-grid');
  if (state.papers.length === 0) {
    grid.innerHTML = `<div class="empty" style="grid-column:1/-1;">No verified papers yet. Drop PDFs into <code>tools\\input\\</code> and click <strong>Scan for New PDFs</strong>.</div>`;
    return;
  }

  grid.innerHTML = state.papers.map(p => {
    const hasSrc = Boolean(p.sourceFile && p.pageCount > 0);
    const pickerOpen = OPEN_PICKERS.has(p.id);
    const srcNote = p.sourceInDone ? ' (in done\\)' : '';
    const pageBadge = `p.${p.source_page || '?'} • ${p.size_kb || '?'} KB`;
    return (
      `<article class="card" data-paper-id="${esc(p.id)}">` +
        `<div class="pending-head" style="margin-bottom:0;">` +
          `<span class="pill pill-green">${esc(pageBadge)}</span>` +
          `<span class="sub" title="${esc(p.sourceFile || '')}">${hasSrc ? esc(p.sourceFile + srcNote) : 'PDF not in input folder'}</span>` +
        `</div>` +
        `<img class="card-preview" data-action="zoom" data-id="${esc(p.id)}" src="${esc(p.image_data_url || '')}" alt="${esc(p.title)}">` +
        `<div><label class="fld">Topic / Title</label><input type="text" class="inp-title" value="${esc(p.title)}"></div>` +
        `<div class="meta-row">` +
          `<div><label class="fld">School</label><input type="text" class="inp-school" value="${esc(p.school)}"></div>` +
          `<div><label class="fld">Year</label><input type="text" class="inp-year" value="${esc(p.year)}"></div>` +
        `</div>` +
        `<div class="card-foot">` +
          `<div class="actions">` +
            `<button type="button" class="btn btn-primary btn-sm" data-action="save-meta" data-id="${esc(p.id)}">💾 Save Info</button>` +
            (hasSrc ? `<button type="button" class="btn btn-sm" data-action="toggle-picker" data-id="${esc(p.id)}">${pickerOpen ? '▲ Hide Pages' : '📄 Change Page'}</button>` : '') +
          `</div>` +
          `<button type="button" class="btn btn-danger btn-sm" data-action="delete" data-id="${esc(p.id)}">🗑️ Delete</button>` +
        `</div>` +
        (hasSrc && pickerOpen ? renderThumbStrip(p.sourceFile, p.pageCount, Number(p.source_page || 0), 'ver:' + p.id) : '') +
      `</article>`
    );
  }).join('');
}

async function refreshState() {
  const state = await apiJson('/api/state');
  renderState(state);
}

document.addEventListener('click', async (ev) => {
  const btn = ev.target.closest('[data-action]');
  if (!btn) return;
  const action = btn.dataset.action;

  if (action === 'open-folder') {
    const target = btn.dataset.target;
    btn.disabled = true;
    try {
      await apiJson('/api/open-folder', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ target }),
      });
      toast(`Opened tools\\${target}\\ in File Explorer`);
    } catch (err) {
      toast(err.message, true);
    } finally {
      btn.disabled = false;
    }
    return;
  }

  if (action === 'zoom') {
    const p = STUDIO_STATE.papers.find(x => x.id === btn.dataset.id);
    if (!p || !p.image_data_url) return;
    document.getElementById('lightbox-img').src = p.image_data_url;
    document.getElementById('lightbox').classList.add('open');
    return;
  }

  if (action === 'toggle-picker') {
    const id = btn.dataset.id;
    if (OPEN_PICKERS.has(id)) OPEN_PICKERS.delete(id);
    else OPEN_PICKERS.add(id);
    renderState(STUDIO_STATE);
    return;
  }

  if (action === 'set-page') {
    const filename = btn.dataset.file;
    const page = Number(btn.dataset.page);
    const cropMode = CROP_MODES[btn.dataset.cropKey] || 'auto';
    btn.disabled = true;
    try {
      const res = await apiJson('/api/set-page', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ filename, page, cropMode }),
      });
      OPEN_PICKERS.delete(res.paper.id);
      renderState(res.state);
      toast(`Extracted ${filename} p.${page} (${res.paper.size_kb} KB)`);
    } catch (err) {
      btn.disabled = false;
      toast(err.message, true);
    }
    return;
  }

  if (action === 'save-meta') {
    const card = btn.closest('.card');
    const id = btn.dataset.id;
    const title = card.querySelector('.inp-title').value.trim();
    const school = card.querySelector('.inp-school').value.trim();
    const yearRaw = card.querySelector('.inp-year').value.trim();
    const year = /^\d{4}$/.test(yearRaw) ? Number(yearRaw) : yearRaw;
    if (!title) { toast('Title cannot be empty.', true); return; }
    btn.disabled = true;
    try {
      const res = await apiJson('/api/update-meta', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id, title, school, year }),
      });
      const idx = STUDIO_STATE.papers.findIndex(x => x.id === id);
      if (idx >= 0) Object.assign(STUDIO_STATE.papers[idx], res.paper);
      toast('Saved paper info.');
    } catch (err) {
      toast(err.message, true);
    } finally {
      btn.disabled = false;
    }
    return;
  }

  if (action === 'delete') {
    const id = btn.dataset.id;
    const p = STUDIO_STATE.papers.find(x => x.id === id);
    if (!confirm(`Remove "${p ? p.title : id}" from compo-paper-pack.json?\n\nYour source PDF stays untouched on disk.`)) return;
    try {
      await apiJson('/api/delete-paper', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id }),
      });
      OPEN_PICKERS.delete(id);
      await refreshState();
      toast('Removed entry from JSON pack (PDF kept).');
    } catch (err) {
      toast(err.message, true);
    }
  }
});

document.addEventListener('change', (ev) => {
  const el = ev.target;
  if (el.dataset && el.dataset.action === 'crop-mode') {
    CROP_MODES[el.dataset.cropKey] = el.value;
  }
});

document.getElementById('btn-scan').addEventListener('click', async (ev) => {
  const btn = ev.currentTarget;
  btn.disabled = true;
  try {
    const res = await apiJson('/api/extract-new', { method: 'POST' });
    renderState(res.state);
    toast(`Scan done: +${res.added} added, ${res.kept} kept, ${res.skipped} need page.`);
  } catch (err) {
    toast(err.message, true);
  } finally {
    btn.disabled = false;
  }
});

document.getElementById('btn-copy-path').addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(STUDIO_STATE.outputPath || '');
    toast('Copied pack JSON path.');
  } catch {
    toast('Copy failed — select path manually.', true);
  }
});

document.getElementById('btn-shutdown').addEventListener('click', async () => {
  try {
    await apiJson('/api/shutdown', { method: 'POST' });
  } catch {}
  document.getElementById('app').innerHTML =
    `<div class="closed-banner">` +
      `<h2 style="justify-content:center;color:#6ee7b7;">✅ Paper Studio Closed Safely</h2>` +
      `<p class="sub">Your pack is saved at <code>${esc(STUDIO_STATE.outputPath)}</code>.</p>` +
      `<p class="sub">Next: Open Compo Helper → <strong>⚙️ Data</strong> → <strong>📥 Import Local Paper Pack (.json)</strong>. You can close this tab.</p>` +
    `</div>`;
});

function closeLb() { document.getElementById('lightbox').classList.remove('open'); }
document.getElementById('lightbox-close').addEventListener('click', closeLb);
document.getElementById('lightbox').addEventListener('click', (ev) => {
  if (ev.target.id === 'lightbox') closeLb();
});
document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape') closeLb(); });

refreshState().catch(err => toast(err.message, true));
</script>
</body>
</html>
"""


def make_handler(
    input_dir: Path,
    output_path: Path,
    skip_reasons: dict[str, str],
    lock: threading.Lock,
) -> type[BaseHTTPRequestHandler]:
    """Create HTTP handler class bound to local Paper Studio paths and state."""

    class PaperStudioHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            sys.stdout.write(f"[PaperStudio] {self.address_string()} - {format % args}\n")
            sys.stdout.flush()

        def _send_bytes(self, status: int, content_type: str, body: bytes, cache_control: str = "no-store") -> None:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", cache_control)
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(body)

        def _send_json(self, status: int, payload: Any) -> None:
            raw = json.dumps(payload).encode("utf-8")
            self._send_bytes(status, "application/json; charset=utf-8", raw)

        def _read_json_body(self) -> dict[str, Any]:
            length = int(self.headers.get("Content-Length") or "0")
            if length > 2 * 1024 * 1024:
                raise ValueError("Request body too large.")
            raw = self.rfile.read(length) if length > 0 else b"{}"
            data = json.loads(raw.decode("utf-8"))
            if not isinstance(data, dict):
                raise ValueError("Expected JSON object.")
            return data

        def do_GET(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            path = parsed.path

            if path == "/":
                self._send_bytes(200, "text/html; charset=utf-8", STUDIO_HTML.encode("utf-8"))
                return

            if path == "/api/state":
                try:
                    with lock:
                        state = build_state(input_dir, output_path, skip_reasons)
                    self._send_json(200, state)
                except Exception as exc:
                    self._send_json(500, {"error": str(exc)})
                return

            if path == "/api/pdf-thumb":
                qs = parse_qs(parsed.query)
                filename = (qs.get("file") or [""])[0]
                page_raw = (qs.get("page") or ["1"])[0]
                if not page_raw.isdigit():
                    self._send_json(400, {"error": "Invalid page number."})
                    return
                try:
                    pdf_path = resolve_safe_pdf(input_dir, filename)
                    raw_webp = render_pdf_thumbnail_webp(pdf_path, int(page_raw))
                    self._send_bytes(200, "image/webp", raw_webp, cache_control="max-age=300")
                except StudioSecurityError as exc:
                    self._send_json(400, {"error": str(exc)})
                except FileNotFoundError as exc:
                    self._send_json(404, {"error": str(exc)})
                except ValueError as exc:
                    self._send_json(400, {"error": str(exc)})
                except Exception as exc:
                    self._send_json(500, {"error": str(exc)})
                return

            self._send_json(404, {"error": "Not found"})

        def do_POST(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            path = parsed.path

            if path == "/api/extract-new":
                try:
                    with lock:
                        stats = run_auto_extract(input_dir, output_path, skip_reasons)
                        state = build_state(input_dir, output_path, skip_reasons)
                    self._send_json(200, {**stats, "state": state})
                except Exception as exc:
                    self._send_json(500, {"error": str(exc)})
                return

            if path == "/api/set-page":
                try:
                    body = self._read_json_body()
                    filename = str(body.get("filename") or "")
                    page_val = body.get("page")
                    if isinstance(page_val, bool) or not isinstance(page_val, int):
                        raise ValueError("page must be an integer (1..N).")
                    crop_mode = str(body.get("cropMode") or "auto")
                    if crop_mode not in ("auto", "full"):
                        crop_mode = "auto"

                    pdf_path = resolve_safe_pdf(input_dir, filename)
                    with lock:
                        merged = ex.load_pack_papers(output_path)
                        paper, _ = ex.extract_single_page(pdf_path, page_val, crop_mode=crop_mode)
                        existing = merged.get(paper["id"])
                        if existing:
                            ex_title = str(existing.get("title") or "").strip()
                            if ex_title and ex_title.lower() != "situation writing":
                                paper["title"] = ex_title
                                if existing.get("school"):
                                    paper["school"] = existing["school"]
                                if existing.get("year") not in (None, ""):
                                    paper["year"] = existing["year"]
                                if existing.get("exam"):
                                    paper["exam"] = existing["exam"]
                        merged[paper["id"]] = paper
                        ex.save_pack_papers(output_path, merged)
                        skip_reasons.pop(pdf_path.name, None)
                        state = build_state(input_dir, output_path, skip_reasons)
                    self._send_json(200, {"ok": True, "paper": paper, "state": state})
                except StudioSecurityError as exc:
                    self._send_json(400, {"error": str(exc)})
                except FileNotFoundError as exc:
                    self._send_json(404, {"error": str(exc)})
                except ValueError as exc:
                    self._send_json(400, {"error": str(exc)})
                except Exception as exc:
                    self._send_json(500, {"error": str(exc)})
                return

            if path == "/api/update-meta":
                try:
                    body = self._read_json_body()
                    pid = str(body.get("id") or "").strip()
                    if not pid:
                        raise ValueError("Missing paper id.")
                    with lock:
                        merged = ex.load_pack_papers(output_path)
                        if pid not in merged:
                            self._send_json(404, {"error": f"Paper not found: {pid}"})
                            return
                        rec = merged[pid]
                        if "title" in body:
                            t = str(body["title"]).strip()
                            if not t:
                                raise ValueError("Title cannot be empty.")
                            rec["title"] = t
                        if "school" in body:
                            rec["school"] = str(body["school"]).strip() or "Past Paper"
                        if "year" in body:
                            rec["year"] = body["year"]
                        if "exam" in body and str(body["exam"]).strip():
                            rec["exam"] = str(body["exam"]).strip()
                        merged[pid] = rec
                        ex.save_pack_papers(output_path, merged)
                    self._send_json(200, {"ok": True, "paper": rec})
                except ValueError as exc:
                    self._send_json(400, {"error": str(exc)})
                except Exception as exc:
                    self._send_json(500, {"error": str(exc)})
                return

            if path == "/api/delete-paper":
                try:
                    body = self._read_json_body()
                    pid = str(body.get("id") or "").strip()
                    if not pid:
                        raise ValueError("Missing paper id.")
                    with lock:
                        merged = ex.load_pack_papers(output_path)
                        if pid not in merged:
                            self._send_json(404, {"error": f"Paper not found: {pid}"})
                            return
                        del merged[pid]
                        ex.save_pack_papers(output_path, merged)
                    self._send_json(200, {"ok": True, "removedId": pid})
                except ValueError as exc:
                    self._send_json(400, {"error": str(exc)})
                except Exception as exc:
                    self._send_json(500, {"error": str(exc)})
                return

            if path == "/api/open-folder":
                try:
                    body = self._read_json_body()
                    target = str(body.get("target") or "").strip()
                    if target == "input":
                        folder = input_dir.resolve()
                    elif target == "output":
                        folder = output_path.parent.resolve()
                    else:
                        raise ValueError("Invalid target; expected 'input' or 'output'.")
                    dry_run = bool(body.get("dryRun", False))
                    if not dry_run:
                        open_local_folder(folder)
                    self._send_json(200, {"ok": True, "target": target, "path": str(folder)})
                except ValueError as exc:
                    self._send_json(400, {"error": str(exc)})
                except Exception as exc:
                    self._send_json(500, {"error": str(exc)})
                return

            if path == "/api/shutdown":
                self._send_json(200, {"ok": True})
                threading.Thread(target=self.server.shutdown, daemon=True).start()
                return

            self._send_json(404, {"error": "Not found"})

    return PaperStudioHandler


def create_server(host: str, port: int, handler_cls: type[BaseHTTPRequestHandler]) -> ThreadingHTTPServer:
    """Bind strictly to loopback host, falling back to ephemeral port 0 if busy."""
    try:
        return ThreadingHTTPServer((host, port), handler_cls)
    except OSError as exc:
        if port == 0:
            raise
        print(f"Port {port} busy ({exc}); falling back to an available port...", file=sys.stderr)
        return ThreadingHTTPServer((host, 0), handler_cls)


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="CompoHelper Local Paper Studio (127.0.0.1)")
    parser.add_argument("--input-dir", default=Path("tools/input"), type=Path, help="Folder containing downloaded PDFs")
    parser.add_argument(
        "--output",
        default=Path("tools/output/compo-paper-pack.json"),
        type=Path,
        help="Cumulative CompoPaperPackV1 JSON output path",
    )
    parser.add_argument("--host", default=DEFAULT_HOST, help="Loopback bind address (default: 127.0.0.1)")
    parser.add_argument("--port", default=DEFAULT_PORT, type=int, help=f"Port (default: {DEFAULT_PORT})")
    parser.add_argument("--no-browser", action="store_true", help="Do not auto-open the browser")
    parser.add_argument("--no-auto-extract", action="store_true", help="Skip initial auto-extraction on startup")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_arg_parser().parse_args(argv)
    if args.host not in ("127.0.0.1", "localhost"):
        print("Refusing non-loopback host for security; use 127.0.0.1.", file=sys.stderr)
        return 2

    try:
        import pymupdf  # noqa: F401
        import PIL  # noqa: F401
    except ImportError as exc:
        print(f"Missing dependency ({exc}). Install with: pip install pymupdf pillow", file=sys.stderr)
        return 2

    input_dir = args.input_dir
    output_path = args.output
    input_dir.mkdir(parents=True, exist_ok=True)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    skip_reasons: dict[str, str] = {}
    if not args.no_auto_extract:
        try:
            stats = run_auto_extract(input_dir, output_path, skip_reasons)
            print(
                f"Startup scan: +{stats['added']} added, {stats['kept']} already in pack, "
                f"{stats['skipped']} need page selection.",
                flush=True,
            )
        except Exception as exc:
            print(f"Startup scan warning: {exc}", file=sys.stderr)

    lock = threading.Lock()
    handler_cls = make_handler(input_dir, output_path, skip_reasons, lock)
    server = create_server(args.host, args.port, handler_cls)
    actual_host, actual_port = server.server_address[:2]
    url = f"http://{actual_host}:{actual_port}/"
    print(f"CompoHelper Paper Studio running at {url}", flush=True)
    print("Click 'Done / Close Studio' in the browser (or press Ctrl+C here) to stop.", flush=True)

    if not args.no_browser:
        threading.Timer(0.35, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Paper Studio...")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
