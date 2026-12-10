@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/misc --timeout 600 --tag batch1 > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t51_batch1.log 2>&1
echo T51B1_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t51_batch1.log
