@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_hello_win.bat
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t62_test_dyn2.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t62_dyn_test3.log 2>&1
echo T623_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t62_dyn_test3.log
