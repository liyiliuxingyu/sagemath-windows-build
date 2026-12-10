@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "INCLUDE=%CONDA_PREFIX%\Library\include;%INCLUDE%"
set "PATH=%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\pplpy_ex\pplpy-0.9.0
python -m pip install --no-build-isolation --no-deps -v . > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\pplpy_build.log 2>&1
echo PIP=%ERRORLEVEL%
