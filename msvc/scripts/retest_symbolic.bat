@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u -c "import sage.all as sage; x=sage.var('x'); print(((x+1)**3).expand(), sage.diff(x**3,x), sage.sin(x).subs(x=1).n())" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t57_symbolic_retest.log 2>&1
echo SYM2_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t57_symbolic_retest.log
