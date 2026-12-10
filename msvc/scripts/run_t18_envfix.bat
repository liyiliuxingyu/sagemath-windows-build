@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
sage -t --serial src/sage/misc/cachefunc.pyx src/sage/misc/functional.py src/sage/misc/prandom.py src/sage/misc/flatten.py src/sage/misc/misc.py src/sage/misc/sage_timeit.py src/sage/misc/lazy_attribute.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_envfix_batch1.log 2>&1
echo ENVFIX_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_envfix_batch1.log
