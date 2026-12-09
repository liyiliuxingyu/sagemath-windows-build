@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "INCLUDE=%CONDA_PREFIX%\Library\include;%INCLUDE%"
cd /d D:\sn\sage-10.10
python -m mesonbuild.mesonmain compile -C build/cp312 -j 1 > D:\sn\singular-port\tdlib_build.log 2>&1
echo TDLIB_BUILD=%ERRORLEVEL%
