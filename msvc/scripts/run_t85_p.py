@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t85_p61.py > D:\sn\singular-port\t85_p61.log 2>&1
echo P61=%ERRORLEVEL% >> D:\sn\singular-port\t85_p61.log
python -X faulthandler -u D:\sn\singular-port\t85_p64.py > D:\sn\singular-port\t85_p64.log 2>&1
echo P64=%ERRORLEVEL% >> D:\sn\singular-port\t85_p64.log
