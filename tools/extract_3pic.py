#!/usr/bin/env python3
"""
Local P5 Paper 1 (Continuous Writing) 3-Picture Extractor for CompoHelper.

Reads user-downloaded PDFs from a local folder, locates the Continuous Writing
page (or uses --page N), trims outer whitespace borders, compresses to WebP
(<= max_kb), and writes a private CompoPaperPackV1 JSON file for local import
into CompoHelper (Settings/Data -> Import Local Paper Pack).
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def score_continuous_writing_page(text: str) -> int:
    """Heuristically score a PDF page's likelihood of being the 3-picture Continuous Writing prompt."""
    if not text:
        return 0
    lower = text.lower()
    score = 0
    if "continuous writing" in lower:
        score += 5
    if "at least 150 words" in lower:
        score += 5
    if "write a composition" in lower:
        score += 4
    if "one or more of these pictures" in lower or "based on the pictures" in lower:
        score += 4
    if "pictures" in lower or "picture" in lower:
        score += 2
    if "situational writing" in lower or "situation writing" in lower:
        score -= 6
    if "model composition" in lower:
        score -= 10
    if "comprehension" in lower or "grammar mcq" in lower:
        score -= 6
    return score


def find_sgtestpaper_prompt_page(doc: Any) -> tuple[int, str] | None:
    """Detect sgtestpaper.com layout where an image-only prompt page precedes a Model Composition page."""
    candidates: list[tuple[bool, int, str]] = []
    for k in range(1, len(doc)):
        model_txt = doc[k].get_text("text") or ""
        lower = model_txt.lower()
        if "model composition" not in lower:
            continue
        if "situational writing" in lower or "situation writing" in lower:
            continue
        prev_page = doc[k - 1]
        prev_txt = (prev_page.get_text("text") or "").strip()
        if len(prev_page.get_images()) >= 1 and len(prev_txt) < 80:
            lines = [ln.strip() for ln in model_txt.splitlines() if ln.strip()]
            title_override = ""
            for i, ln in enumerate(lines):
                if "model composition" not in ln.lower():
                    continue
                # Pattern A: "<Topic> - Model Composition" (e.g. Nanyang)
                cand_a = re.sub(r"\s*[-–—:]\s*model composition.*$", "", ln, flags=re.I).strip(" -–—:")
                if cand_a and cand_a.lower() != ln.lower() and len(cand_a) <= 80:
                    title_override = cand_a
                    break
                # Pattern B: "Model Composition - <Topic>" (not "Continuous Writing")
                cand_b = re.sub(r"^model composition\s*[-–—:]\s*", "", ln, flags=re.I).strip(" -–—:")
                if cand_b and "continuous writing" not in cand_b.lower() and cand_b.lower() != ln.lower() and len(cand_b) <= 80:
                    title_override = cand_b
                    break
                # Pattern C: "Model Composition - Continuous Writing\n<Topic>" (e.g. MahaBodhi, NanHua, Raffles)
                if i + 1 < len(lines) and len(lines[i + 1]) <= 80:
                    title_override = lines[i + 1]
                break
            candidates.append(("continuous writing" in lower, k - 1, title_override))

    if not candidates:
        return None
    # Prefer explicit "Continuous Writing" match; tie-break toward later pages (Part 2 follows Part 1 SW)
    candidates.sort(key=lambda item: (item[0], item[1]))
    _, best_idx, best_title = candidates[-1]
    return (best_idx, best_title)


def make_paper_id(pdf_path: Path) -> str:
    """Return deterministic ID for a PDF filename stem."""
    slug = re.sub(r"[^a-z0-9]+", "-", pdf_path.stem.lower()).strip("-") or "paper"
    return f"pp-{slug}"


def parse_paper_metadata(pdf_path: Path, page_text: str, title_override: str = "") -> dict[str, Any]:
    """Derive school, year, exam label, and topic title from filename and extracted page text."""
    stem = pdf_path.stem
    clean_stem = re.sub(r"[_-]+", " ", stem).strip()

    year_match = re.search(r"\b(20\d{2})\b", f"{clean_stem} {page_text}")
    year: Any = int(year_match.group(1)) if year_match else ""

    school_part = re.sub(
        r"\b(20\d{2}|p5|p6|english|paper\s*1|eoy|sa1|sa2|wa\d*|prelim|compo|composition)\b",
        "",
        clean_stem,
        flags=re.I,
    )
    school = re.sub(r"\s+", " ", school_part).strip(" -_") or "Past Paper"

    exam = "P5 Paper 1"
    for tag in ("EOY", "SA2", "SA1", "WA3", "WA2", "WA1", "Prelim"):
        if re.search(rf"\b{tag}\b", clean_stem, re.I):
            exam = f"P5 {tag.upper()} Paper 1"
            break

    title = title_override.strip()
    if not title:
        topic_match = re.search(
            r"write a composition of at least 150 words about\s+([^\.\n\r]+)",
            page_text or "",
            flags=re.I,
        )
        if topic_match:
            title = re.sub(r"\s+", " ", topic_match.group(1)).strip(" .:\"'")
    if not title:
        title = clean_stem[:80] or "Composition Prompt"

    return {
        "id": make_paper_id(pdf_path),
        "school": school,
        "year": year,
        "exam": exam,
        "title": title,
        "theme_hint": "",
    }


def _trim_whitespace(pil_img: Any, pad: int = 18) -> Any:
    """Trim outer near-white scanner margins while preserving a safe padding border."""
    from PIL import ImageChops

    rgb = pil_img.convert("RGB")
    bg = rgb.copy()
    bg.paste((255, 255, 255), (0, 0, rgb.width, rgb.height))
    diff = ImageChops.difference(rgb, bg)
    diff = ImageChops.add(diff, diff, 2.0, -25)
    bbox = diff.getbbox()
    if not bbox:
        return rgb
    left = max(0, bbox[0] - pad)
    top = max(0, bbox[1] - pad)
    right = min(rgb.width, bbox[2] + pad)
    bottom = min(rgb.height, bbox[3] + pad)
    if (right - left) < 120 or (bottom - top) < 120:
        return rgb
    return rgb.crop((left, top, right, bottom))


def encode_webp_data_url(pil_img: Any, max_width: int = 1000, quality: int = 75, max_kb: int = 180) -> tuple[str, int]:
    """Resize and adaptively compress an image to a WebP data URL within max_kb."""
    from PIL import Image

    img = pil_img.convert("RGB")
    target_bytes = max_kb * 1024

    def _encode(w_limit: int, q: int) -> bytes:
        work = img
        if work.width > w_limit:
            ratio = w_limit / float(work.width)
            work = work.resize((w_limit, max(1, int(work.height * ratio))), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        work.save(buf, format="WEBP", quality=q, method=6)
        return buf.getvalue()

    raw = _encode(max_width, quality)
    for w_limit, q in ((max_width, 60), (max_width, 48), (800, 42), (720, 34)):
        if len(raw) <= target_bytes:
            break
        raw = _encode(w_limit, q)

    b64 = base64.b64encode(raw).decode("ascii")
    return f"data:image/webp;base64,{b64}", len(raw)


def _render_and_store_page(
    doc: Any,
    image_cls: Any,
    pdf_path: Path,
    chosen_idx: int,
    chosen_text: str,
    title_override: str,
    crop_mode: str,
    max_width: int,
    quality: int,
    max_kb: int,
    dpi: int,
) -> tuple[dict[str, Any], int]:
    """Rasterize chosen PDF page, trim borders, compress to WebP, and return normalized paper dict."""
    pix = doc[chosen_idx].get_pixmap(dpi=dpi, alpha=False)
    pil_img = image_cls.open(io.BytesIO(pix.tobytes("png")))
    if crop_mode == "auto":
        pil_img = _trim_whitespace(pil_img)

    data_url, byte_len = encode_webp_data_url(
        pil_img, max_width=max_width, quality=quality, max_kb=max_kb
    )
    meta = parse_paper_metadata(pdf_path, chosen_text, title_override=title_override)
    paper = {
        **meta,
        "image_data_url": data_url,
        "pictures": [
            {"id": "pic1", "label": "Picture 1"},
            {"id": "pic2", "label": "Picture 2"},
            {"id": "pic3", "label": "Picture 3"},
        ],
        "source_filename": pdf_path.name,
        "source_page": chosen_idx + 1,
        "size_kb": round(byte_len / 1024, 1),
    }
    return paper, byte_len


def load_pack_papers(output_path: Path) -> dict[str, dict[str, Any]]:
    """Load existing CompoPaperPackV1 papers keyed by id; return {} if output_path does not exist."""
    merged: dict[str, dict[str, Any]] = {}
    if not output_path.exists():
        return merged
    existing = json.loads(output_path.read_text(encoding="utf-8"))
    if not isinstance(existing, dict) or not isinstance(existing.get("papers"), list):
        raise ValueError("missing 'papers' array")
    for item in existing["papers"]:
        if isinstance(item, dict) and item.get("id"):
            merged[str(item["id"])] = item
    return merged


def save_pack_papers(output_path: Path, merged: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Write merged papers dict as CompoPaperPackV1 JSON and return the written pack payload."""
    pack = {
        "packFormat": "compo-paper-pack",
        "packVersion": "1.0",
        "generatedAt": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "papers": list(merged.values()),
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(pack, indent=2), encoding="utf-8")
    return pack


def extract_single_page(
    pdf_path: Path,
    page_1based: int,
    crop_mode: str = "auto",
    max_width: int = 1000,
    quality: int = 75,
    max_kb: int = 180,
    dpi: int = 150,
    title_override: str = "",
) -> tuple[dict[str, Any], int]:
    """Extract a single 1-based page from pdf_path and return (paper_dict, webp_byte_len)."""
    import pymupdf as fitz  # PyMuPDF
    from PIL import Image

    doc = fitz.open(pdf_path)
    try:
        page_count = len(doc)
        if not (1 <= page_1based <= page_count):
            raise ValueError(f"Page {page_1based} out of range (1..{page_count})")
        chosen_idx = page_1based - 1
        chosen_text = doc[chosen_idx].get_text("text") or ""
        return _render_and_store_page(
            doc, Image, pdf_path, chosen_idx, chosen_text, title_override,
            crop_mode, max_width, quality, max_kb, dpi,
        )
    finally:
        doc.close()


def extract_pdfs(
    input_dir: Path,
    output_path: Path,
    explicit_page: int | None,
    crop_mode: str,
    max_width: int,
    quality: int,
    max_kb: int,
    dpi: int,
    single_file: str | None = None,
    force: bool = False,
    overwrite: bool = False,
    interactive: bool = False,
) -> int:
    """Process PDFs in input_dir and merge-upsert into a CompoPaperPackV1 JSON bundle."""
    try:
        import pymupdf as fitz  # PyMuPDF
        from PIL import Image
    except ImportError as exc:
        print(
            f"Missing dependency ({exc}). Install locally with:\n  pip install pymupdf pillow",
            file=sys.stderr,
        )
        return 2

    merged: dict[str, dict[str, Any]] = {}
    if output_path.exists() and not overwrite:
        try:
            merged = load_pack_papers(output_path)
        except Exception as exc:
            print(
                f"Existing pack {output_path} could not be parsed ({exc}). Refusing to overwrite; pass --overwrite to rebuild.",
                file=sys.stderr,
            )
            return 1

    if single_file:
        cand = input_dir / single_file
        target = cand if cand.exists() else Path(single_file)
        if not target.exists() or not target.is_file():
            print(f"Target PDF not found: {single_file}", file=sys.stderr)
            return 1
        pdf_files = [target]
    else:
        pdf_files = sorted(input_dir.glob("*.pdf"))
        if not pdf_files:
            print(f"No .pdf files found in {input_dir}", file=sys.stderr)
            return 1

    allow_reextract = force or (explicit_page is not None) or (single_file is not None)
    extracted_count = 0
    already_count = 0
    skipped: list[tuple[Path, str, int]] = []

    for pdf_path in pdf_files:
        pid = make_paper_id(pdf_path)
        if pid in merged and not allow_reextract:
            already_count += 1
            print(f"KEEP {pdf_path.name} (already in pack)")
            continue

        doc = fitz.open(pdf_path)
        try:
            page_count = len(doc)
            if page_count == 0:
                skipped.append((pdf_path, "empty PDF", 0))
                continue

            chosen_idx: int | None = None
            chosen_text = ""
            title_override = ""

            if explicit_page is not None:
                idx = explicit_page - 1
                if 0 <= idx < page_count:
                    chosen_idx = idx
                    chosen_text = doc[idx].get_text("text") or ""
                else:
                    skipped.append((pdf_path, f"--page {explicit_page} out of range 1..{page_count}", page_count))
                    continue
            else:
                sg_match = find_sgtestpaper_prompt_page(doc)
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
                        sc = score_continuous_writing_page(txt)
                        if sc > best_score:
                            best_score = sc
                            best_idx = idx
                            best_text = txt

                    if best_score < 4:
                        reason = "scanned/no selectable text" if total_chars < 40 else f"low match score ({best_score})"
                        skipped.append((pdf_path, reason, page_count))
                        continue
                    chosen_idx = best_idx
                    chosen_text = best_text

            paper, byte_len = _render_and_store_page(
                doc, Image, pdf_path, chosen_idx, chosen_text, title_override,
                crop_mode, max_width, quality, max_kb, dpi,
            )
            merged[paper["id"]] = paper
            extracted_count += 1
            print(f"OK   {pdf_path.name} (p.{chosen_idx + 1}) -> {byte_len // 1024} KB | {paper['title']}")
        finally:
            doc.close()

    if interactive and skipped:
        remaining_skipped: list[tuple[Path, str, int]] = []
        for idx_s, (pdf_path, reason, page_count) in enumerate(skipped):
            if page_count == 0:
                remaining_skipped.append((pdf_path, reason, page_count))
                continue
            try:
                ans = input(
                    f'\nSkipped "{pdf_path.name}" ({reason}).\n'
                    f"Enter page number (1-{page_count}, or press Enter to skip): "
                ).strip()
            except (EOFError, KeyboardInterrupt):
                remaining_skipped.extend(skipped[idx_s:])
                break
            if not ans:
                remaining_skipped.append((pdf_path, reason, page_count))
                continue
            if not ans.isdigit() or not (1 <= int(ans) <= page_count):
                print(f"Invalid page '{ans}' (expected 1-{page_count}); skipping.")
                remaining_skipped.append((pdf_path, reason, page_count))
                continue

            chosen_idx = int(ans) - 1
            doc = fitz.open(pdf_path)
            try:
                chosen_text = doc[chosen_idx].get_text("text") or ""
                paper, byte_len = _render_and_store_page(
                    doc, Image, pdf_path, chosen_idx, chosen_text, "",
                    crop_mode, max_width, quality, max_kb, dpi,
                )
                merged[paper["id"]] = paper
                extracted_count += 1
                print(f"OK   {pdf_path.name} (p.{chosen_idx + 1}) -> {byte_len // 1024} KB | {paper['title']}")
            finally:
                doc.close()
        skipped = remaining_skipped

    save_pack_papers(output_path, merged)

    print(
        f"\nSummary: +{extracted_count} added/updated, {already_count} already in pack, "
        f"{len(skipped)} skipped | Total in pack: {len(merged)} -> {output_path}"
    )
    if skipped:
        print("Skipped (fix a single file without touching others):")
        for pdf_path, reason, _ in skipped:
            print(f'  - {pdf_path.name} ({reason}) -> .\\tools\\run_extract.bat --file "{pdf_path.name}" --page N')
    return 0


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Extract P5 Paper 1 Continuous Writing 3-pic pages from local PDFs into cumulative CompoPaperPackV1 JSON."
    )
    parser.add_argument("--input-dir", required=True, type=Path, help="Folder containing downloaded Paper 1 PDFs")
    parser.add_argument("--output", default=Path("compo-paper-pack.json"), type=Path, help="Output JSON pack path")
    parser.add_argument("--file", dest="single_file", default=None, help="Extract only this PDF filename and merge into --output")
    parser.add_argument("--page", type=int, default=None, help="Explicit 1-based page number override for scanned PDFs")
    parser.add_argument("--force", action="store_true", help="Re-extract PDFs even if already present in --output")
    parser.add_argument("--overwrite", action="store_true", help="Discard existing --output pack and rebuild from scratch")
    parser.add_argument("--interactive", action="store_true", help="Prompt for page numbers on any skipped PDFs")
    parser.add_argument("--crop-mode", choices=["auto", "full"], default="auto", help="Trim outer whitespace (auto) or keep full page")
    parser.add_argument("--max-width", type=int, default=1000, help="Max image width in px (default: 1000)")
    parser.add_argument("--quality", type=int, default=75, help="Initial WebP quality (default: 75)")
    parser.add_argument("--max-kb", type=int, default=180, help="Target max WebP size per paper in KB (default: 180)")
    parser.add_argument("--dpi", type=int, default=150, help="Render DPI for PDF page rasterization (default: 150)")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)
    if not args.input_dir.exists() or not args.input_dir.is_dir():
        print(f"Input directory does not exist: {args.input_dir}", file=sys.stderr)
        return 1
    return extract_pdfs(
        input_dir=args.input_dir,
        output_path=args.output,
        explicit_page=args.page,
        crop_mode=args.crop_mode,
        max_width=args.max_width,
        quality=args.quality,
        max_kb=args.max_kb,
        dpi=args.dpi,
        single_file=args.single_file,
        force=args.force,
        overwrite=args.overwrite,
        interactive=args.interactive,
    )


if __name__ == "__main__":
    raise SystemExit(main())
