@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
set "GAP_ROOT=D:/sn/winports/gap/runtime/opt/gap-4.16.1"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_gap_import_steps.py > D:\sn\singular-port\test_gap_import_steps.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_gap_import_steps.log
