@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "SAGE_NUM_THREADS=1"
set "SAGE_DOC=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc"
set "SAGE_DOC_SRC=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc"
set "SAGE_DOCBUILD_SKIP_SOURCES=1"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_docs_batch.py html reference_top
echo REFTOP2=%ERRORLEVEL%
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_summary.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build\summary2.txt 2>&1
echo SUMMARY2=%ERRORLEVEL%
type D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build\summary2.txt
echo REFTOP_DONE
