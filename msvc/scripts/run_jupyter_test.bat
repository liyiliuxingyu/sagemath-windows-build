@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
sage -n jupyter > D:\sn\singular-port\jupyter_server.log 2>&1
echo JUPYTER_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\jupyter_server.log
