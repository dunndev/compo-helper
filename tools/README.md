# Local 3-Picture Past Paper Extractor (`tools/extract_3pic.py`)

Extracts P5 Paper 1 (Continuous Writing) 3-picture pages from **locally downloaded** PDFs (e.g. from `sgtestpaper.com`) into a private `compo-paper-pack.json` that you import directly into CompoHelper's device-only IndexedDB.

> **Privacy & Copyright Note:** `.gitignore` blocks `*.pdf`, `compo-paper-pack*.json`, `tools/input/`, and `tools/output/` so copyrighted school papers stay strictly on your PC / Android device and are never pushed to GitHub.

## 1. Install Dependencies (Once on PC)
```bash
pip install pymupdf pillow
```

## 2. Extract Downloaded PDFs
Put your downloaded P5 Paper 1 PDFs in `tools/input/` (or any folder), then run:

```bash
python tools/extract_3pic.py --input-dir tools/input --output compo-paper-pack.json
```

### Handling Scanned (Image-Only) PDFs
If a PDF has no selectable text, the script skips it and asks for `--page N`. Check which page has the 3 pictures and run it explicitly:

```bash
python tools/extract_3pic.py --input-dir tools/input --page 2 --output compo-paper-pack-scanned.json
```

## 3. Import into CompoHelper
1. Open CompoHelper → **⚙️ Data**.
2. Click **📥 Import Local Paper Pack (.json)** and select `compo-paper-pack.json`.
3. Open **📝 Plan → 📚 Prompt Bank & Local Papers** to pick any imported paper and start your 5-minute pre-write plan.
