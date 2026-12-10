@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "INCLUDE=%CONDA_PREFIX%\Library\include;%INCLUDE%"
set "SAGE_DOC=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc"
set "SAGE_NUM_THREADS=1"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u src\build-docs.py --use-cdns --no-prune-empty-dirs -S=-Q en/tutorial html > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docbuild_tutorial.log 2>&1
echo DOCBUILD=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docbuild_tutorial.log
