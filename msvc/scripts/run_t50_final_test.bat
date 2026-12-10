@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
sage -t --serial src/sage/interfaces/gap.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t50_gap_dt3.log 2>&1
echo GAPDT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t50_gap_dt3.log
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_factor_rate3.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\factor_rate3.log 2>&1
echo RATE=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\factor_rate3.log
