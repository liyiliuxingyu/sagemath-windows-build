@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
sage -t --serial src/sage/rings/polynomial/multi_polynomial_libsingular.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t60_mpoly_doctest.log 2>&1
echo MPOLY_DT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t60_mpoly_doctest.log
