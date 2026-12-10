@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "INCLUDE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\shim;D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim;%CONDA_PREFIX%\Library\include;%INCLUDE%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
ninja -C build/cp312 -j 2 "src/sage/libs/singular/function.cp312-win_amd64.pyd" "src/sage/libs/singular/groebner_strategy.cp312-win_amd64.pyd" "src/sage/libs/singular/option.cp312-win_amd64.pyd" "src/sage/libs/singular/polynomial.cp312-win_amd64.pyd" "src/sage/libs/singular/ring.cp312-win_amd64.pyd" "src/sage/libs/singular/singular.cp312-win_amd64.pyd"
echo NINJA_EXIT=%ERRORLEVEL%
