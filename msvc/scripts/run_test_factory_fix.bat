@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
python -u "D:\sn\singular-port/test_factory_fix.py" 2>&1 | findstr /V "IIMAP JJMAP"
echo EXIT=%ERRORLEVEL%
