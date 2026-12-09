@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
python -u check_final.py > D:\sn\singular-port\t61_check_final2.log 2>&1
echo CF2_RC=%ERRORLEVEL% >> D:\sn\singular-port\t61_check_final2.log
