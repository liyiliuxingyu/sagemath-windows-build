@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/misc/cachefunc.pyx src/sage/misc/lazy_attribute.pyx src/sage/misc/functional.py > D:\sn\singular-port\t18_afterfix.log 2>&1
echo AFTERFIX_RC=%ERRORLEVEL% >> D:\sn\singular-port\t18_afterfix.log
