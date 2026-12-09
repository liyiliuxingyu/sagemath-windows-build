@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/rings/rational_field.py > D:\sn\singular-port\dt_ratfield_alone.log 2>&1
echo RATFIELD_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_ratfield_alone.log
