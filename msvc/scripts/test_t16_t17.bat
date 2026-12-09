@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
echo === timeout test (10s, should TIMEOUT and kill child) ===
sage -t --windows-isolated --isolated-timeout 10 D:\sn\singular-port\doctest_demo.py
echo TIMEOUT_TEST_EXIT=%ERRORLEVEL%
echo === pass test ===
sage -t --windows-isolated --isolated-timeout 600 D:\sn\singular-port\doctest_demo.py
echo PASS_TEST_EXIT=%ERRORLEVEL%
echo === parallel jobs=2 test ===
sage -t --windows-isolated --isolated-timeout 600 --isolated-jobs 2 D:\sn\singular-port\doctest_demo.py D:\sn\singular-port\doctest_demo2.py
echo PARALLEL_TEST_EXIT=%ERRORLEVEL%
echo ALL_T16_T17_DONE
