@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
set "CHECK_TIMEOUT=180"
python -u check_final.py > D:\sn\singular-port\t49_check_final.log 2>&1
echo CHECKFINAL_RC=%ERRORLEVEL% >> D:\sn\singular-port\t49_check_final.log
