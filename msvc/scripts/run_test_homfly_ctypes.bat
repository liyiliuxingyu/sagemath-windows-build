@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
python -u D:\sn\singular-port\test_homfly_ctypes.py > D:\sn\singular-port\test_homfly_ctypes.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_homfly_ctypes.log
