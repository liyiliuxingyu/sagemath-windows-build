@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
sage -t --serial D:\sn\singular-port\doctest_demo.py > D:\sn\singular-port\doctest_serial_test.log 2>&1
echo SAGE_T_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\doctest_serial_test.log
