@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/misc/functional.py src/sage/misc/cachefunc.pyx > D:\sn\singular-port\t18_modularfix.log 2>&1
echo MODFIX_RC=%ERRORLEVEL% >> D:\sn\singular-port\t18_modularfix.log
