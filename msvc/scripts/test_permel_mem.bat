@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_gap_mem.py "PGU(8,2)" > D:\sn\singular-port\gap_pgu_default.log 2>&1
echo RC_DEFAULT=%ERRORLEVEL% >> D:\sn\singular-port\gap_pgu_default.log
sage -t --serial src/sage/groups/perm_gps/permgroup_element.pyx > D:\sn\singular-port\dt_permel_mem.log 2>&1
echo PERMEL_MEM_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_permel_mem.log
