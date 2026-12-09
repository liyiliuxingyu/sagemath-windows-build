@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/misc/prandom.py > D:\sn\singular-port\test_prandom_debug.log 2>&1
echo PRANDOM_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_prandom_debug.log
