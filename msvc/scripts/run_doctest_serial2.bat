@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -m sage.doctest --serial D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_demo.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_serial_test2.log 2>&1
echo PYDOCTEST_EXIT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_serial_test2.log
