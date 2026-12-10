@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
ninja -C build/cp312 > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\m4ri_rebuild.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\m4ri_rebuild.log
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
python -X faulthandler -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_m4ri.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_m4ri2.log 2>&1
echo TEST=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_m4ri2.log
