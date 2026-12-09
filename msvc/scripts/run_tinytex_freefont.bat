@echo off
set "TT=D:\sn\winports\tinytex\TinyTeX"
set "PATH=%TT%\bin\windows;%PATH%"
cd /d "%TT%"
bin\windows\tlmgr.bat install --repository http://mirrors.aliyun.com/CTAN/systems/texlive/tlnet --no-verify-downloads freefont >> D:\sn\winports\tinytex-install\tlmgr4.log 2>&1
echo FREEFONT_RC=%ERRORLEVEL% >> D:\sn\winports\tinytex-install\tlmgr4.log
bin\windows\kpsewhich.exe FreeSerif.otf >> D:\sn\winports\tinytex-install\tlmgr4.log 2>&1
bin\windows\kpsewhich.exe FreeSans.otf >> D:\sn\winports\tinytex-install\tlmgr4.log 2>&1
