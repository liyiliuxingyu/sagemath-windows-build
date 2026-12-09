@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\t56_timed.py > D:\sn\singular-port\t56_timed.log 2>&1
echo TIMED_RC=%ERRORLEVEL% >> D:\sn\singular-port\t56_timed.log
