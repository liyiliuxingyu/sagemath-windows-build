@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
echo === TEST A: run with cwd = install/share/singular ===
cd /d D:\sn\singular-port\install\share\singular
python -X faulthandler -u D:\sn\singular-port\t71_step.py > D:\sn\singular-port\t71_stepA.log 2>&1
echo A=%ERRORLEVEL% >> D:\sn\singular-port\t71_stepA.log
echo === TEST B: SINGULARPATH set explicitly ===
cd /d D:\sn\sage-10.10
set "SINGULARPATH=D:/sn/singular-port/install/share/singular/LIB;D:/sn/singular-port/install/share/singular"
python -X faulthandler -u D:\sn\singular-port\t71_step.py > D:\sn\singular-port\t71_stepB.log 2>&1
echo B=%ERRORLEVEL% >> D:\sn\singular-port\t71_stepB.log
