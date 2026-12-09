@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "PATH=%CONDA_PREFIX%\Library\bin;D:\sn\singular-port\install\lib;%PATH%"
set "MESONPY_EDITABLE_SKIP=D:\sn\sage-10.10\build\cp312"
set "SINGULARPATH=D:\sn\singular-port\install\share\singular\LIB"
set "SINGULAR_ROOT_DIR=D:\sn\singular-port\install"
cd /d D:\sn\sage-10.10
python -u "D:\sn\singular-port\test_singular_func.py" > "D:\sn\singular-port\test_singular_func.log" 2>&1
echo PYEXIT=%ERRORLEVEL%
