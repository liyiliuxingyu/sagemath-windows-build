@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -X importtime -c "import sage.all" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\import_profile_stdout.log 2> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\import_profile.log
echo PROF_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\import_profile.log
