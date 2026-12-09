@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
python D:\sn\singular-port\diag_homfly_dll.py > D:\sn\singular-port\diag_homfly.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\diag_homfly.log
