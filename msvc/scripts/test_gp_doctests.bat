@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/interfaces/gp.py > D:\sn\singular-port\dt_gp.log 2>&1
echo GP_DT_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_gp.log
sage -t --serial src/sage/groups/perm_gps/permgroup_element.pyx > D:\sn\singular-port\dt_permel_gp.log 2>&1
echo PERMEL_GP_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_permel_gp.log
