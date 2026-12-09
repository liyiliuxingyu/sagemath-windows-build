@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -t src/sage/groups/perm_gps/permgroup_element.pyx > D:\sn\singular-port\doctest_permel2.log 2>&1
echo PERMEL2_RC=%ERRORLEVEL% >> D:\sn\singular-port\doctest_permel2.log
sage -t src/sage/libs/gap/libgap.pyx > D:\sn\singular-port\doctest_libgap3.log 2>&1
echo LIBGAP3_RC=%ERRORLEVEL% >> D:\sn\singular-port\doctest_libgap3.log
