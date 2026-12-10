@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/rings --timeout 900 --tag batch3 > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t59_batch3b.log 2>&1
echo T59B3B_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t59_batch3b.log
