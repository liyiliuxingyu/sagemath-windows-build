@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\singular-port
python -u port.py doctor > doctor.log 2>&1
echo DOCTOR_EXIT=%ERRORLEVEL% >> doctor.log
