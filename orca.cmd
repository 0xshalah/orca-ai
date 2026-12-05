@echo off
cd /d "%~dp0"
where python >nul 2>nul
if %errorlevel%==0 (
  python -m orca_ai %*
) else (
  py -3 -m orca_ai %*
)
