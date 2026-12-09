@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
python port.py verify --quick > D:\sn\singular-port\final_verify_quick.log 2>&1
echo VQ_RC=%ERRORLEVEL% >> D:\sn\singular-port\final_verify_quick.log
python port.py doctor > D:\sn\singular-port\final_doctor.log 2>&1
echo DOC_RC=%ERRORLEVEL% >> D:\sn\singular-port\final_doctor.log
