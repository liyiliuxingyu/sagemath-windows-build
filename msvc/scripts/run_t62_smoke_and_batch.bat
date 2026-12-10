@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t62_smoke.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t62_smoke.log 2>&1
echo SMOKE_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t62_smoke.log
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/rings --timeout 900 --tag batch3 >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t59_batch3c.log 2>&1
echo B3C_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t59_batch3c.log
