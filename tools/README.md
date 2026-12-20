# Local 3-Picture Past Paper Studio (`tools/paper_studio.py`)

Visual, zero-memorization extractor and verifier for P5 Paper 1 (Continuous Writing) 3-picture PDFs (e.g. from `sgtestpaper.com`). Writes **cumulatively** into a single `tools/output/compo-paper-pack.json` for local import into CompoHelper's device-only IndexedDB.

> **Privacy & Copyright Note:** `.gitignore` blocks `*.pdf`, `compo-paper-pack*.json`, `tools/input/`, and `tools/output/` so copyrighted school papers stay strictly on your PC / tablet and are never pushed to GitHub. The Paper Studio server binds strictly to `127.0.0.1` (loopback only).

## 1. Visual Workflow (Recommended — Zero CLI Flags)
1. **Drop PDFs** into `tools\input\`.
2. **Double-click `tools\run_extract.bat`** (opens **CompoHelper Paper Studio** at `http://127.0.0.1:8866`).
   - New PDFs are auto-extracted cumulatively; existing entries are never overwritten.
   - **Scanned / skipped PDFs** appear under **Needs Page Selection** with clickable `p1..pN` thumbnails. Click the 3-picture page to extract it.
   - **Wrong page?** Click **📄 Change Page** on any verified card (works even if the PDF is in `tools\input\done\`) and click the right page thumbnail.
   - **Wrong title/school/year?** Edit inline and click **💾 Save Info**.
   - **Bad entry?** Click **🗑️ Delete** (removes from JSON only; your source `.pdf` stays safe on disk).
3. Click **🛑 Done / Close Studio** when finished.

## 2. Import & Sync PC → Tablet Safely
1. **On PC:** Open CompoHelper → **⚙️ Data → 📥 Import Local Paper Pack (.json)** and select `tools\output\compo-paper-pack.json`.
2. **PC → Tablet:** Send that single `tools\output\compo-paper-pack.json` file to your tablet (Quick Share, Drive, Telegram, or USB) and tap **📥 Import Local Paper Pack (.json)** there.
   - **Never** use **Restore from JSON Backup** just to sync papers—full backup restore overwrites the tablet's streaks, XP, and SRS schedule.
3. Open **📝 Plan → 📚 Prompt Bank & Local Papers** to pick any paper (or **⚙️ Data → Manage Imported Local Papers** to view/rename/delete).

## 3. Advanced (CLI / Drag-and-Drop Fallback)
- **Drag-and-drop:** Drag a `.pdf` file onto `tools\run_extract.bat` to run interactive CLI extraction for that single file.
- **Explicit page/flags:** `.\tools\run_extract.bat --file "Paper.pdf" --page 5`
  - `--force`: Re-extract PDFs even if already in the pack.
  - `--overwrite`: Rebuild `tools\output\compo-paper-pack.json` from scratch.
