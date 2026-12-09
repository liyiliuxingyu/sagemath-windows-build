@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
python -m sage.doctest --serial D:\sn\singular-port\doctest_demo.py > D:\sn\singular-port\doctest_serial_test2.log 2>&1
echo PYDOCTEST_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\doctest_serial_test2.log
