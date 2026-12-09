@echo off
set "TT=D:\sn\winports\tinytex\TinyTeX"
set "PATH=%TT%\bin\windows;%PATH%"
cd /d "%TT%"
bin\windows\tlmgr.bat option repository https://mirrors.aliyun.com/CTAN/systems/texlive/tlnet > D:\sn\winports\tinytex-install\tlmgr2.log 2>&1
echo REPO2_RC=%ERRORLEVEL% >> D:\sn\winports\tinytex-install\tlmgr2.log
bin\windows\tlmgr.bat install platex ptex2pdf jsclasses collection-langjapanese collection-langchinese xetex collection-xetex collection-luatex collection-fontsrecommended collection-latexextra >> D:\sn\winports\tinytex-install\tlmgr2.log 2>&1
echo INSTALL2_RC=%ERRORLEVEL% >> D:\sn\winports\tinytex-install\tlmgr2.log
bin\windows\platex.exe --version >> D:\sn\winports\tinytex-install\tlmgr2.log 2>&1
bin\windows\kpsewhich.exe ctex.sty >> D:\sn\winports\tinytex-install\tlmgr2.log 2>&1
bin\windows\kpsewhich.exe luatexja.sty >> D:\sn\winports\tinytex-install\tlmgr2.log 2>&1
bin\windows\kpsewhich.exe jsarticle.cls >> D:\sn\winports\tinytex-install\tlmgr2.log 2>&1
