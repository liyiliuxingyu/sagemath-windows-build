@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
python -u -X faulthandler "D:\sn\singular-port/test_qf_patch.py" 2>&1
echo EXIT=%ERRORLEVEL%
