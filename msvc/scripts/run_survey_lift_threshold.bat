@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-tmp-dot"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
"%CONDA_PREFIX%\python.exe" -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_lift_threshold.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_lift_threshold.log 2>&1
echo RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_lift_threshold.log