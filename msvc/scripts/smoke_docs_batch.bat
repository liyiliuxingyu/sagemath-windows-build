@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "PYTHONUTF8=1"
set "SAGE_NUM_THREADS=1"
set "SAGE_DOC=D:\sn\sage-10.10\build\cp312\src\doc"
set "SAGE_DOC_SRC=D:\sn\sage-10.10\build\cp312\src\doc"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\build_docs_batch.py inventory en/faq reference/references > D:\sn\singular-port\docs_build\smoke.log 2>&1
echo SMOKE_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\docs_build\smoke.log
