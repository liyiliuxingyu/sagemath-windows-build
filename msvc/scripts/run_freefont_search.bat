@echo off
set "TT=D:\sn\winports\tinytex\TinyTeX"
set "PATH=%TT%\bin\windows;%PATH%"
cd /d "%TT%"
bin\windows\tlmgr.bat search --global --file "FreeSerif*" > D:\sn\winports\tinytex-install\freefont_search.log 2>&1
echo S1=%ERRORLEVEL% >> D:\sn\winports\tinytex-install\freefont_search.log
bin\windows\tlmgr.bat search --global --file "FreeSans*" >> D:\sn\winports\tinytex-install\freefont_search.log 2>&1
echo S2=%ERRORLEVEL% >> D:\sn\winports\tinytex-install\freefont_search.log
