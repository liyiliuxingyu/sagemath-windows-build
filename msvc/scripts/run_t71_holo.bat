@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t71_holo.py > D:\sn\singular-port\t71_holo.log 2>&1
echo HOLO=%ERRORLEVEL% >> D:\sn\singular-port\t71_holo.log
