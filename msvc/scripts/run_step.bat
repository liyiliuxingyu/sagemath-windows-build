@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "PATH=%CONDA_PREFIX%\Library\bin;%PATH%"
set "MESONPY_EDITABLE_SKIP=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_step.py"
echo PYEXIT=%ERRORLEVEL%
