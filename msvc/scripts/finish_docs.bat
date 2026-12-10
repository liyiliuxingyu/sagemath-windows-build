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
echo ==== FIX reference_top _static conflict ====
if exist "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc\html\en\reference\_static" rd /s /q "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc\html\en\reference\_static"
echo ==== RERUN FAILED INVENTORIES ====
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\rerun_failed_docs.py inventory
echo RERUN_INV=%ERRORLEVEL%
echo ==== REBUILD reference_top ====
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_docs_batch.py html reference_top
echo REFTOP=%ERRORLEVEL%
echo ==== RETRY combinat HTML ====
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_docs_batch.py html reference/combinat
echo COMBINAT=%ERRORLEVEL%
echo ==== SUMMARY ====
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_summary.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build\summary.txt 2>&1
echo SUMMARY=%ERRORLEVEL%
type D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build\summary.txt
echo FINISH_DOCS_DONE
