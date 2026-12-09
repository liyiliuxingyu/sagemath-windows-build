@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -c "from sage.libs.gap.libgap import libgap; print(libgap(1+2)); print(libgap.eval('Size(SymmetricGroup(4))'))" > D:\sn\singular-port\test_sage_cli_gap.log 2>&1
echo CLI_RC=%ERRORLEVEL% >> D:\sn\singular-port\test_sage_cli_gap.log
sage -t src/sage/groups/perm_gps/permgroup_element.pyx > D:\sn\singular-port\test_doctest_permgroup_element.log 2>&1
echo DOCTEST_RC=%ERRORLEVEL% >> D:\sn\singular-port\test_doctest_permgroup_element.log
