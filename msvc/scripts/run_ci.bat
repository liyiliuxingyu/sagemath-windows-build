@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
python -u ci_check.py %* > ci_run.log 2>&1
echo CI_RC=%ERRORLEVEL% >> ci_run.log
type ci_run.log
