@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
sage -t --serial src/sage/rings/rational_field.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_ratfield_alone.log 2>&1
echo RATFIELD_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_ratfield_alone.log
