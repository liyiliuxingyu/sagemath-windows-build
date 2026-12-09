@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\singular-port
python port.py verify --quick > D:\sn\singular-port\verify_quick_t28.log 2>&1
echo VERIFY_RC=%ERRORLEVEL% >> D:\sn\singular-port\verify_quick_t28.log
cd /d D:\sn\sage-10.10
sage -c "from sage.all import *; print(ZZ(2)+2); print(SymmetricGroup(4).order()); print(len(dir()))" > D:\sn\singular-port\test_all_smoke.log 2>&1
echo SMOKE_RC=%ERRORLEVEL% >> D:\sn\singular-port\test_all_smoke.log
