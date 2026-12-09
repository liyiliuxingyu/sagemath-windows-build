@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
python -u -X faulthandler D:\sn\singular-port\test_t12_homfly3.py > D:\sn\singular-port\test_t12_homfly3.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_t12_homfly3.log
