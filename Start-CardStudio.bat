@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  python server.py --lan
) else (
  py server.py --lan
)
pause
