@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python port.py verify --quick > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\final_verify_quick.log 2>&1
echo VQ_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\final_verify_quick.log
python port.py doctor > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\final_doctor.log 2>&1
echo DOC_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\final_doctor.log
