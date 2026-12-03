@echo off
setlocal
cd /d "%~dp0.."
if not exist ".venv\Scripts\python.exe" (
  echo [ERROR] Local .venv not found. Run: python -m venv .venv ^&^& .venv\Scripts\pip install pymupdf pillow
  pause
  exit /b 1
)
if /i "%~x1"==".pdf" goto :dragdrop
".venv\Scripts\python.exe" "tools\extract_3pic.py" --input-dir "tools\input" --output "tools\output\compo-paper-pack.json" --interactive %*
goto :done

:dragdrop
if "%~1"=="" goto :done
if /i "%~x1"==".pdf" (
  ".venv\Scripts\python.exe" "tools\extract_3pic.py" --input-dir "tools\input" --output "tools\output\compo-paper-pack.json" --interactive --file "%~1"
)
shift
goto :dragdrop

:done
echo.
pause
