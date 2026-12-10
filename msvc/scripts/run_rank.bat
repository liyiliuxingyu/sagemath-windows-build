@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_rank.py" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_rank.log" 2>&1
echo EXIT=%ERRORLEVEL%
