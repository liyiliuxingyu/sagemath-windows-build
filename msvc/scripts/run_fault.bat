@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "PATH=%CONDA_PREFIX%\Library\bin;%PATH%"
set "MESONPY_EDITABLE_SKIP=D:\sn\sage-10.10\build\cp312"
cd /d D:\sn\sage-10.10
python -X faulthandler -u "D:\sn\singular-port\t_fault.py" 2>&1
echo EXIT=%ERRORLEVEL%
