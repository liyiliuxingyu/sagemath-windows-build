@echo off
set "TT=D:\sn\winports\tinytex\TinyTeX"
set "PATH=%TT%\bin\windows;%PATH%"
cd /d "%TT%"
bin\windows\tlmgr.bat install --repository http://mirrors.aliyun.com/CTAN/systems/texlive/tlnet --no-verify-downloads platex ptex2pdf jsclasses collection-langjapanese collection-langchinese collection-xetex collection-luatex collection-latexextra > D:\sn\winports\tinytex-install\tlmgr3.log 2>&1
echo INSTALL3_RC=%ERRORLEVEL% >> D:\sn\winports\tinytex-install\tlmgr3.log
bin\windows\platex.exe --version >> D:\sn\winports\tinytex-install\tlmgr3.log 2>&1
bin\windows\xelatex.exe --version >> D:\sn\winports\tinytex-install\tlmgr3.log 2>&1
bin\windows\kpsewhich.exe ctex.sty >> D:\sn\winports\tinytex-install\tlmgr3.log 2>&1
bin\windows\kpsewhich.exe luatexja.sty >> D:\sn\winports\tinytex-install\tlmgr3.log 2>&1
bin\windows\kpsewhich.exe jsarticle.cls >> D:\sn\winports\tinytex-install\tlmgr3.log 2>&1
