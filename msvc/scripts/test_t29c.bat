@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
python -m pip install --no-input notebook > D:\sn\singular-port\pip_notebook.log 2>&1
echo PIP_NOTEBOOK_EXIT=%ERRORLEVEL%
python -c "import notebook; print('notebook', notebook.__version__)"
