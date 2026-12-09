@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t71_step.py > D:\sn\singular-port\t71_step.log 2>&1
echo STEP_RC=%ERRORLEVEL% >> D:\sn\singular-port\t71_step.log
