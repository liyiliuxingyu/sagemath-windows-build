@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/libs/gap/util.pyx src/sage/libs/gap/element.pyx src/sage/libs/gap/libgap.pyx > D:\sn\singular-port\dt_gap_files_feat.log 2>&1
echo GAPFILES_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_gap_files_feat.log
sage -t --serial src/sage/interfaces/gap.py > D:\sn\singular-port\dt_gap_iface_feat.log 2>&1
echo GAPIFACE_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_gap_iface_feat.log
