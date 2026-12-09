@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -c "from sage.interfaces.gap import gap; print(gap('1+1')); print(gap('SymmetricGroup(3)'))" > D:\sn\singular-port\test_gap_pexpect.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_gap_pexpect.log
