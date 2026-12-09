@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "PYTHONUTF8=1"
cd /d D:\sn\sage-10.10
set "SAGE_DOC=D:\sn\sage-10.10\build\cp312\src\doc"
python src\build-docs.py --all-documents all > D:\sn\singular-port\docs_build\docs_all.txt 2> D:\sn\singular-port\docs_build\docs_all.err
echo ALL_EXIT=%ERRORLEVEL%
python src\build-docs.py --all-documents reference > D:\sn\singular-port\docs_build\docs_ref.txt 2> D:\sn\singular-port\docs_build\docs_ref.err
echo REF_EXIT=%ERRORLEVEL%
