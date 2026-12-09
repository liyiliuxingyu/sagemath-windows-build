@echo off
set "TT=D:\sn\winports\tinytex"
if not exist "%TT%" mkdir "%TT%"
"D:\sn\winports\7zip\7z.exe" x "D:\sn\winports\tinytex-install\tinytex.exe" -o"%TT%" -y > D:\sn\winports\tinytex-install\ex.log 2>&1
echo EX_RC=%ERRORLEVEL% >> D:\sn\winports\tinytex-install\ex.log
set "PATH=%TT%\bin\windows;%PATH%"
where tlmgr.bat >> D:\sn\winports\tinytex-install\ex.log 2>&1
cd /d "%TT%"
bin\windows\tlmgr.bat option repository https://mirrors.aliyun.com/CTAN/systems/texlive/tlnet >> D:\sn\winports\tinytex-install\tlmgr.log 2>&1
echo REPO_RC=%ERRORLEVEL% >> D:\sn\winports\tinytex-install\tlmgr.log
bin\windows\tlmgr.bat install platex jsclasses collection-langjapanese collection-langchinese xetex collection-xetex collection-luatex collection-fontsrecommended collection-latexextra >> D:\sn\winports\tinytex-install\tlmgr.log 2>&1
echo INSTALL_RC=%ERRORLEVEL% >> D:\sn\winports\tinytex-install\tlmgr.log
bin\windows\platex.exe --version >> D:\sn\winports\tinytex-install\tlmgr.log 2>&1
bin\windows\kpsewhich.exe ctex.sty >> D:\sn\winports\tinytex-install\tlmgr.log 2>&1
bin\windows\kpsewhich.exe luatexja.sty >> D:\sn\winports\tinytex-install\tlmgr.log 2>&1
