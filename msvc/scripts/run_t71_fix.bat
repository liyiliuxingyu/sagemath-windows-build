@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
ninja -C build/cp312 "src/sage/libs/singular/singular.cp312-win_amd64.pyd" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_rebuild_singular.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_rebuild_singular.log
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
python -X faulthandler -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_step.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_stepC.log 2>&1
echo C=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_stepC.log
