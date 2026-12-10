@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "SAGE_NUM_THREADS=1"
set "SAGE_LATEX_ENGINE=pdflatex"
set "SAGE_DOC=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc"
set "SAGE_DOC_SRC=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc"
set "SAGE_DOCBUILD_SKIP_SOURCES=1"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_docs_batch.py pdf reference/spkg > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build\t20_subset_spkg.log 2>&1
echo SUBSET_EXIT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build\t20_subset_spkg.log
