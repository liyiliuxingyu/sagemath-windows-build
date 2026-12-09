@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t71_gf2e_fallback.py > D:\sn\singular-port\t71_gf2e_fallback.log 2>&1
echo FB=%ERRORLEVEL% >> D:\sn\singular-port\t71_gf2e_fallback.log
python -X faulthandler -u D:\sn\singular-port\t71_step.py > D:\sn\singular-port\t71_stepE.log 2>&1
echo STEPE=%ERRORLEVEL% >> D:\sn\singular-port\t71_stepE.log
