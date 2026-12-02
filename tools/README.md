# Local 3-Picture Past Paper Extractor (`tools/extract_3pic.py`)

Extracts P5 Paper 1 (Continuous Writing) 3-picture pages from **locally downloaded** PDFs (e.g. from `sgtestpaper.com`) and **merges them cumulatively** into `tools/output/compo-paper-pack.json` for import into CompoHelper's device-only IndexedDB.

> **Privacy & Copyright Note:** `.gitignore` blocks `*.pdf`, `compo-paper-pack*.json`, `tools/input/`, and `tools/output/` so copyrighted school papers stay strictly on your PC / tablet and are never pushed to GitHub.

## 1. Extract New PDFs (Cumulative Merge — Safe to Re-run)
Drop downloaded P5 Paper 1 PDFs into `tools/input/`, then run:

```powershell
.\tools\run_extract.bat
```

- Already-extracted PDFs are skipped automatically (`KEEP ... (already in pack)`).
- Existing entries inside `tools/output/compo-paper-pack.json` are **never overwritten** when you add new PDFs.

## 2. Fixing One Skipped Scanned PDF
If a scanned PDF has no selectable text, the script skips it and prints the exact fix command targeting just that file:

```powershell
.\tools\run_extract.bat --file "NanHua_2024.pdf" --page 4
```

This extracts page `4` of `NanHua_2024.pdf` and merges it into the same `tools/output/compo-paper-pack.json`.

### Optional Flags
- `--force`: Re-extract PDFs even if their ID is already in the pack.
- `--overwrite`: Discard `tools/output/compo-paper-pack.json` and rebuild from scratch.

## 3. Import & Sync PC → Tablet Safely
1. **On PC:** Open CompoHelper → **⚙️ Data → 📥 Import Local Paper Pack (.json)** and select `tools\output\compo-paper-pack.json`.
2. **PC → Tablet:** Send that single `tools\output\compo-paper-pack.json` file to your tablet (Quick Share, Dropbox/Drive, Telegram, or USB) and import it on the tablet using **📥 Import Local Paper Pack (.json)**.
   - **Never** use **Restore from JSON Backup** just to sync papers—full backup restore overwrites the tablet's streaks, XP, and SRS schedule.
3. Open **📝 Plan → 📚 Prompt Bank & Local Papers** to pick any imported paper and start your 5-minute pre-write plan.
