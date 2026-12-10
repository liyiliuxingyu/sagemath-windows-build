@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python port.py doctor > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\PORT_DOCTOR.log 2>&1
echo DOCTOR_EXIT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\PORT_DOCTOR.log
python port.py verify --quick > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\PORT_VERIFY_QUICK.log 2>&1
echo VERIFY_EXIT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\PORT_VERIFY_QUICK.log
