@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -t src/sage/libs/gap/util.pyx > D:\sn\singular-port\dt_util3.log 2>&1
echo util_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_util3.log
sage -t src/sage/libs/gap/element.pyx > D:\sn\singular-port\dt_element3.log 2>&1
echo element_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_element3.log
sage -t src/sage/libs/gap/libgap.pyx > D:\sn\singular-port\dt_libgap4.log 2>&1
echo libgap_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_libgap4.log
sage -t src/sage/groups/perm_gps/permgroup_element.pyx > D:\sn\singular-port\dt_permel3.log 2>&1
echo permel_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_permel3.log
