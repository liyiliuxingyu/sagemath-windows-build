@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "SAGE_NUM_THREADS=1"
set "SAGE_DOC=D:\sn\sage-10.10\build\cp312\src\doc"
set "SAGE_DOC_SRC=D:\sn\sage-10.10\build\cp312\src\doc"
set "SAGE_DOCBUILD_SKIP_SOURCES=1"
cd /d D:\sn\sage-10.10
echo ==== HTML reference (combinat skipped) ====
python -u D:\sn\singular-port\build_docs_master.py html D:\sn\singular-port\docs_build\list_ref_html.txt 8
echo HTML_REF_EXIT=%ERRORLEVEL%
echo ==== HTML main ====
python -u D:\sn\singular-port\build_docs_master.py html D:\sn\singular-port\docs_build\list_main_html.txt 8
echo HTML_MAIN_EXIT=%ERRORLEVEL%
echo HTML_DONE
