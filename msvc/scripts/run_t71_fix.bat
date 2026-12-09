@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/libs/singular/singular.cp312-win_amd64.pyd" > D:\sn\singular-port\t71_rebuild_singular.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t71_rebuild_singular.log
cd /d D:\sn\sage-10.10
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
python -X faulthandler -u D:\sn\singular-port\t71_step.py > D:\sn\singular-port\t71_stepC.log 2>&1
echo C=%ERRORLEVEL% >> D:\sn\singular-port\t71_stepC.log
