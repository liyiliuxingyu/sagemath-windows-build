@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "PATH=%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\winports\pkgs\pplpy_ex\pplpy-0.9.0
mkdir .testcy 2>nul
cython -M --fast-fail -3 --cplus -X freethreading_compatible=True ppl\generator.pyx -o .testcy\generator.cpp > D:\sn\singular-port\cython_test.log 2>&1
echo CY=%ERRORLEVEL% >> D:\sn\singular-port\cython_test.log
