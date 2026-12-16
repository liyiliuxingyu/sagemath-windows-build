@echo off
setlocal EnableExtensions
set "BASE=%LOCALAPPDATA%\SageMath"
if defined SAGE_INSTALL_BASE set "BASE=%SAGE_INSTALL_BASE%"
set "TARGET=%BASE%\SageMath-11.0.rc0-win64"
if not exist "%BASE%" mkdir "%BASE%"
if exist "%TARGET%" rmdir /s /q "%TARGET%"
echo Extracting SageMath 11.0.rc0 to:
echo   %TARGET%
echo This may take a few minutes...
"%~dp07zr.exe" x "%~dp0SageMath-11.0.rc0-win64-portable.7z" "-o%BASE%" -y >nul
if not exist "%TARGET%\sage.bat" (
  echo ERROR: extraction failed
  exit /b 1
)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0install.ps1" -Target "%TARGET%"
echo.
echo Install complete.
echo Run: "%TARGET%\sage.bat"
exit /b 0
