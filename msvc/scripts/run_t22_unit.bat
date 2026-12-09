@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
set "SAGE_DOC=D:\sn\sage-10.10\build\cp312\src\doc"
set "SAGE_DOC_SRC=D:\sn\sage-10.10\build\cp312\src\doc"
python -u D:\sn\singular-port\test_t22_unit.py
echo UNIT_EXIT=%ERRORLEVEL%
