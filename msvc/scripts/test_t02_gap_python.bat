@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "GAP_PREFIX=D:\sn\winports\gap-msvc"
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_t02_gap_python.py > D:\sn\singular-port\test_t02_gap_python.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_t02_gap_python.log
