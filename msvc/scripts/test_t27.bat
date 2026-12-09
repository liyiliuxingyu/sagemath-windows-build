@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
python -c "import os; from sage.features.sagemath import sagemath_doc_html; print('SAGE_DOC:', os.environ.get('SAGE_DOC')); print('feature:', sagemath_doc_html().is_present())"
echo EXIT=%ERRORLEVEL%
