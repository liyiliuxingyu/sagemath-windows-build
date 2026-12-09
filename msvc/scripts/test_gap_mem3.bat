@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
set "SAGE_GAP_MEMORY=128m"
python -u D:\sn\singular-port\test_gap_mem.py "PGU(8,2)" > D:\sn\singular-port\gap_pgu_128.log 2>&1
echo RC128=%ERRORLEVEL% >> D:\sn\singular-port\gap_pgu_128.log
