@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u port.py doctor > doctor.log 2>&1
echo DOCTOR_EXIT=%ERRORLEVEL% >> doctor.log
