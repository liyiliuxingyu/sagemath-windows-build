@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
echo START %TIME% > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\import_test.log
python -u -c "print('importing'); from sage.all import *; print('imported', version())" >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\import_test.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\import_test.log
