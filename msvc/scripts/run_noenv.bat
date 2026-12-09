@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
cd /d D:\sn\sage-10.10
python -u "D:\sn\singular-port\test_extra.py" > "D:\sn\singular-port\test_extra_noenv.log" 2>&1
echo EXTRA_EXIT=%ERRORLEVEL%
python -u "D:\sn\singular-port\test_elliptic.py" > "D:\sn\singular-port\test_elliptic_noenv.log" 2>&1
echo ELLIPTIC_EXIT=%ERRORLEVEL%
