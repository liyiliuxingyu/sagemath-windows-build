@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul 2>&1
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "LDFLAGS="
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "INCLUDE=%CONDA_PREFIX%\Library\include;%INCLUDE%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -m mesonbuild.mesonmain configure build/cp312 -Dc_link_args= -Dcpp_link_args= > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\meson_clear_linkargs.log 2>&1
echo CONFIGURE=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\meson_clear_linkargs.log
python -m mesonbuild.mesonmain compile -C build/cp312 -j 1 > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fullbuild_gap9.log 2>&1
echo COMPILE=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fullbuild_gap9.log
