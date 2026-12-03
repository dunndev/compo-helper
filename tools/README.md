# Local 3-Picture Past Paper Extractor (`tools/extract_3pic.py`)

Extracts P5 Paper 1 (Continuous Writing) 3-picture pages from **locally downloaded** PDFs (e.g. from `sgtestpaper.com`) and **merges them cumulatively** into `tools/output/compo-paper-pack.json` for import into CompoHelper's device-only IndexedDB.

> **Privacy & Copyright Note:** `.gitignore` blocks `*.pdf`, `compo-paper-pack*.json`, `tools/input/`, and `tools/output/` so copyrighted school papers stay strictly on your PC / tablet and are never pushed to GitHub.

## 1. Extract New PDFs (Zero Typing)
- **Batch folder:** Drop PDFs into `tools/input/` and double-click `tools/run_extract.bat` (or run `.\tools\run_extract.bat`).
- **Drag-and-drop:** Drag any `.pdf` file (from `Downloads\`, `tools\input\done\`, etc.) directly onto `tools\run_extract.bat` in Windows Explorer.

How it behaves:
- Already-extracted PDFs are skipped automatically (`KEEP ... (already in pack)`).
- Existing entries inside `tools/output/compo-paper-pack.json` are **never overwritten**.
- If a pure-scan PDF cannot be auto-detected, `run_extract.bat` prompts you right there:
  `Enter page number (1-6, or press Enter to skip):` — just type the page digit and press Enter.

### Optional CLI Flags
- `--force`: Re-extract PDFs even if their ID is already in the pack.
- `--overwrite`: Discard `tools/output/compo-paper-pack.json` and rebuild from scratch.

## 2. Import & Sync PC → Tablet Safely
1. **On PC:** Open CompoHelper → **⚙️ Data → 📥 Import Local Paper Pack (.json)** and select `tools\output\compo-paper-pack.json`.
2. **PC → Tablet:** Send that single `tools\output\compo-paper-pack.json` file to your tablet (Quick Share, Dropbox/Drive, Telegram, or USB) and import it on the tablet using **📥 Import Local Paper Pack (.json)**.
   - **Never** use **Restore from JSON Backup** just to sync papers—full backup restore overwrites the tablet's streaks, XP, and SRS schedule.
3. Open **📝 Plan → 📚 Prompt Bank & Local Papers** to pick any imported paper and start your 5-minute pre-write plan.
