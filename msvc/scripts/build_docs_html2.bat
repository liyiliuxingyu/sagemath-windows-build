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
echo ==== HTML reference (combinat skipped) ====
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_docs_master.py html D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build\list_ref_html.txt 8
echo HTML_REF_EXIT=%ERRORLEVEL%
echo ==== HTML main ====
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_docs_master.py html D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_build\list_main_html.txt 8
echo HTML_MAIN_EXIT=%ERRORLEVEL%
echo HTML_DONE
