@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
python -c "import os; print('skip=', os.environ.get('MESONPY_EDITABLE_SKIP')); import sage; print('sage import ok')"
echo IMPORT_EXIT=%ERRORLEVEL%
