@echo off
set "TT=D:\sn\winports\tinytex-install"
if not exist "%TT%" mkdir "%TT%"
cd /d "%TT%"
if not exist tinytex.exe curl.exe -L --ssl-no-revoke --retry 2 --max-time 3600 -o tinytex.exe "https://github.com/rstudio/tinytex-releases/releases/download/v2026.12.04/TinyTeX-1-windows-v2026.12.04.exe" > dl.log 2>&1
echo DL_RC=%ERRORLEVEL% >> dl.log
if not exist tinytex.exe goto :done
tinytex.exe /VERYSILENT /SUPPRESSMSGBOXES /NORESTART /DIR="D:\sn\winports\tinytex" > inst.log 2>&1
echo INST_RC=%ERRORLEVEL% >> inst.log
:done
