@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t60_verify_flint.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t60_verify_flint.log 2>&1
echo VF_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t60_verify_flint.log
sage -t --serial src/sage/interfaces/gap.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t60_gap_dt2.log 2>&1
echo GAPDT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t60_gap_dt2.log
