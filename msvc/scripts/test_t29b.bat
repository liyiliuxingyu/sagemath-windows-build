@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
echo ==== notebook? ====
python -c "import notebook; print('notebook', notebook.__version__)"
echo NB_EXIT=%ERRORLEVEL%
echo ==== pip install jupyterlab ====
python -m pip install --no-input jupyterlab > D:\sn\singular-port\pip_jupyterlab.log 2>&1
echo PIP_EXIT=%ERRORLEVEL%
tail -5 D:\sn\singular-port\pip_jupyterlab.log 2>nul
