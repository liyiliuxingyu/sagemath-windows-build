@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -t src/sage/all.py > D:\sn\singular-port\dt_all.log 2>&1
echo ALL_DT_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_all.log
