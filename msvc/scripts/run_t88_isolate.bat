@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t88_c1.py > D:\sn\singular-port\t88_c1.log 2>&1
echo C_c1=%ERRORLEVEL% >> D:\sn\singular-port\t88_c1.log
python -X faulthandler -u D:\sn\singular-port\t88_c2.py > D:\sn\singular-port\t88_c2.log 2>&1
echo C_c2=%ERRORLEVEL% >> D:\sn\singular-port\t88_c2.log
python -X faulthandler -u D:\sn\singular-port\t88_c3.py > D:\sn\singular-port\t88_c3.log 2>&1
echo C_c3=%ERRORLEVEL% >> D:\sn\singular-port\t88_c3.log
python -X faulthandler -u D:\sn\singular-port\t88_c4.py > D:\sn\singular-port\t88_c4.log 2>&1
echo C_c4=%ERRORLEVEL% >> D:\sn\singular-port\t88_c4.log
python -X faulthandler -u D:\sn\singular-port\t88_c5.py > D:\sn\singular-port\t88_c5.log 2>&1
echo C_c5=%ERRORLEVEL% >> D:\sn\singular-port\t88_c5.log