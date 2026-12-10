@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -X faulthandler -u "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_ntlff.py" 2>&1
echo EXIT=%ERRORLEVEL%
