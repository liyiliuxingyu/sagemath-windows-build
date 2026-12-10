@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
set "CHECK_TIMEOUT=180"
python -u check_final.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t49_check_final2.log 2>&1
echo CHECKFINAL_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t49_check_final2.log
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u -c "import sage.all as sage; x=sage.var('x'); print(((x+1)**3).expand(), sage.diff(x**3,x), sage.sin(x).subs(x=1).n())" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_symbolic.log 2>&1
echo SYM_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_symbolic.log
python -u -c "import sage.all as sage; print(sage.gamma(5), sage.bessel_J(1,2).n(), sage.zeta(2))" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_special.log 2>&1
echo SPEC_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t56_special.log
