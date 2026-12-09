@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_gap_mem.py "PGU(2,3)" > D:\sn\singular-port\gap_pgu_small.log 2>&1
echo SMALL_RC=%ERRORLEVEL% >> D:\sn\singular-port\gap_pgu_small.log
set "SAGE_GAP_MEMORY=1024m"
python -u D:\sn\singular-port\test_gap_mem.py "PGU(8,2)" > D:\sn\singular-port\gap_pgu_big.log 2>&1
echo BIG_RC=%ERRORLEVEL% >> D:\sn\singular-port\gap_pgu_big.log
