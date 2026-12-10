@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
sage -n jupyter > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\jupyter_server.log 2>&1
echo JUPYTER_EXIT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\jupyter_server.log
