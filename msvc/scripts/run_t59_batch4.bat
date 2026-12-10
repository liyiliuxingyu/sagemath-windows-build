@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/matrix --timeout 900 --tag batch4 >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t59_batch4.log 2>&1
echo B4_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t59_batch4.log
