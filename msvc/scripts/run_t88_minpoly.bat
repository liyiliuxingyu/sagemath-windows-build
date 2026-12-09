@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t88_eb1.py > D:\sn\singular-port\t88_eb1.log 2>&1
echo C_eb1=%ERRORLEVEL% >> D:\sn\singular-port\t88_eb1.log
python -X faulthandler -u D:\sn\singular-port\t88_eb2.py > D:\sn\singular-port\t88_eb2.log 2>&1
echo C_eb2=%ERRORLEVEL% >> D:\sn\singular-port\t88_eb2.log
python -X faulthandler -u D:\sn\singular-port\t88_eb3.py > D:\sn\singular-port\t88_eb3.log 2>&1
echo C_eb3=%ERRORLEVEL% >> D:\sn\singular-port\t88_eb3.log
python -X faulthandler -u D:\sn\singular-port\t88_eb4.py > D:\sn\singular-port\t88_eb4.log 2>&1
echo C_eb4=%ERRORLEVEL% >> D:\sn\singular-port\t88_eb4.log