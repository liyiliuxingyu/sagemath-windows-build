@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t77_libgap_test.py > D:\sn\singular-port\t77_libgap_test.log 2>&1
echo LG=%ERRORLEVEL% >> D:\sn\singular-port\t77_libgap_test.log
