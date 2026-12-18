@echo off
setlocal
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Python not found in PATH. Install Python 3.8+ first.
  pause
  exit /b 1
)

python "%~dp0fix_sagemath_wheel.py" %*
echo.
pause
