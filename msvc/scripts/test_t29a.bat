@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
echo ==== kernelspecs ====
jupyter kernelspec list
echo KS_EXIT=%ERRORLEVEL%
echo ==== jupyterlab? ====
python -c "import jupyterlab; print('jupyterlab', jupyterlab.__version__)"
echo ==== sage kernel dirs ====
dir /b "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\share\jupyter\kernels" 2>nul
