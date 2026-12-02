@echo off
setlocal
cd /d "%~dp0.."
if not exist ".venv\Scripts\python.exe" (
  echo [ERROR] Local .venv not found. Run: python -m venv .venv ^&^& .venv\Scripts\pip install pymupdf pillow
  pause
  exit /b 1
)
".venv\Scripts\python.exe" "tools\extract_3pic.py" --input-dir "tools\input" --output "tools\output\compo-paper-pack.json" %*
echo.
pause
