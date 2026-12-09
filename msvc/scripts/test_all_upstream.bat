@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
python -u -c "from sage.all import *; print('SAGE_ALL_IMPORT_OK')" > D:\sn\singular-port\test_all_upstream.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_all_upstream.log
