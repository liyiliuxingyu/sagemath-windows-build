@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
sage -t src/sage/libs/gap/element.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_element.log 2>&1
echo ELEMENT_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_element.log
sage -t src/sage/libs/gap/libgap.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_libgap.log 2>&1
echo LIBGAP_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_libgap.log
sage -t src/sage/groups/perm_gps/permgroup_element.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_permgroup_element.log 2>&1
echo PERMEL_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_permgroup_element.log
