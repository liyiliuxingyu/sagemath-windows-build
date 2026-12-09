@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\winports\gap-msvc
python -u D:\sn\singular-port\smoke_gap_true.py > D:\sn\singular-port\smoke_gap_true.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\smoke_gap_true.log
