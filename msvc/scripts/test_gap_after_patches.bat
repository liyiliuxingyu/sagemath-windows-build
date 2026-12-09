@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/interfaces/gap.py > D:\sn\singular-port\dt_gap_iface2.log 2>&1
echo GAPIFACE2_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_gap_iface2.log
sage -t --serial src/sage/libs/gap/libgap.pyx src/sage/libs/gap/util.pyx src/sage/libs/gap/element.pyx > D:\sn\singular-port\dt_gap_files2.log 2>&1
echo GAPFILES2_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_gap_files2.log
