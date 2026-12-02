# CompoHelper v2.5.1 Stable Rollback Archive

This folder preserves an exact byte-for-byte snapshot of **v2.5.1** (`521513b`, git tag `v2.5.1-stable`) before introducing **v2.6.0** (Live 5-Min Pre-Write Companion & Local 3-Pic Extractor).

## Why Rollback Is 100% Lossless
`v2.6.0` keeps `CompoHelperEnglishDB` at **IndexedDB version 2** untouched and isolates planner data (`prewrite_plans`, `paper_packs`) in a separate database (`CompoHelperPlannerDB` v1). Rolling back to `v2.5.1` will **never** throw an IndexedDB `VersionError` and preserves all streaks, XP, cards, and session logs.

## How to Roll Back

### Option A — Git (Recommended)
```bash
git checkout v2.5.1-stable -- index.html sw.js manifest.json
git commit -m "rollback: restore CompoHelper v2.5.1-stable"
git push origin main
```

### Option B — Manual Copy
Copy `index.html`, `sw.js`, and `manifest.json` from `archive/v2.5.1/` back to the repository root, commit, and push.

On Android, open **⚙️ Settings → 🔄 Refresh App Cache (Keeps Data)** (available in v2.5.1+) to pull the rolled-back files immediately without wiping IndexedDB.
