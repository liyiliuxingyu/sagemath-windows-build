@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t60_seed_test2.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t60_seed_test2.log 2>&1
echo T2_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t60_seed_test2.log
