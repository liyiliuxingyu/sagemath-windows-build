@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/rings/integer.pyx > D:\sn\singular-port\t18_integer.log 2>&1
echo T18_INT_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\t18_integer.log
