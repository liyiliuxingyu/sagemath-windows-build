@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -c "from sage.interfaces.gp import gp; print('gp 2+2 =', gp('2+2')); print('gp factor =', gp('factor(10)')); print('gp Vecsmall =', gp('Vecsmall([5,1,4,3,2])'))" > D:\sn\singular-port\test_gp_interface2.log 2>&1
echo GP_IFACE_RC=%ERRORLEVEL% >> D:\sn\singular-port\test_gp_interface2.log
