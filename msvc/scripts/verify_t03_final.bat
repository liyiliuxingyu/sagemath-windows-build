@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_t03_auto.py > D:\sn\singular-port\test_t03_auto.log 2>&1
echo AUTO_RC=%ERRORLEVEL% >> D:\sn\singular-port\test_t03_auto.log
python -u D:\sn\singular-port\test_t02_t03_gap.py > D:\sn\singular-port\test_t02_t03_gap2.log 2>&1
echo REG_RC=%ERRORLEVEL% >> D:\sn\singular-port\test_t02_t03_gap2.log
sage -t src/sage/groups/perm_gps/permgroup_element.pyx > D:\sn\singular-port\dt_permel4.log 2>&1
echo PERMEL4_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_permel4.log
