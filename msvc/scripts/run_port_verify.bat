@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u port.py verify --quick > verify_quick.log 2>&1
echo VERIFY_EXIT=%ERRORLEVEL% >> verify_quick.log
