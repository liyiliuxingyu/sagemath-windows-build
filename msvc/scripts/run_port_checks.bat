@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\singular-port
python port.py doctor > D:\sn\singular-port\PORT_DOCTOR.log 2>&1
echo DOCTOR_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\PORT_DOCTOR.log
python port.py verify --quick > D:\sn\singular-port\PORT_VERIFY_QUICK.log 2>&1
echo VERIFY_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\PORT_VERIFY_QUICK.log
