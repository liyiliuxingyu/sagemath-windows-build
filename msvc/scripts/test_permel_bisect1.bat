@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial --optional=sage src/sage/groups/perm_gps/permgroup_element.pyx > D:\sn\singular-port\dt_permel_noopt.log 2>&1
echo NOOPT_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_permel_noopt.log
sage -t --serial --hide all src/sage/groups/perm_gps/permgroup_element.pyx > D:\sn\singular-port\dt_permel_hideall.log 2>&1
echo HIDEALL_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_permel_hideall.log
