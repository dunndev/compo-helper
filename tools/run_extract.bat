@echo off
setlocal
cd /d "%~dp0.."
if not exist ".venv\Scripts\python.exe" (
  echo [ERROR] Local .venv not found. Run: python -m venv .venv ^&^& .venv\Scripts\pip install pymupdf pillow
  pause
  exit /b 1
)

if "%~1"=="" goto :studio
if /i "%~x1"==".pdf" goto :dragdrop
".venv\Scripts\python.exe" "tools\extract_3pic.py" --input-dir "tools\input" --output "tools\output\compo-paper-pack.json" --interactive %*
goto :done

:studio
".venv\Scripts\python.exe" "tools\paper_studio.py" --input-dir "tools\input" --output "tools\output\compo-paper-pack.json" --port 8866
if errorlevel 1 pause
exit /b %errorlevel%

:dragdrop
if "%~1"=="" goto :done
if /i "%~x1" NEQ ".pdf" goto :dragnext
".venv\Scripts\python.exe" "tools\extract_3pic.py" --input-dir "tools\input" --output "tools\output\compo-paper-pack.json" --interactive --file "%~1"
:dragnext
shift
goto :dragdrop

:done
echo.
pause
