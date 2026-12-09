@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t85_test5.py > D:\sn\singular-port\t85_test5.log 2>&1
echo T5=%ERRORLEVEL% >> D:\sn\singular-port\t85_test5.log
