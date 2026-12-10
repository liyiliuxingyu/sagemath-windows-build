@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1
set "LDFLAGS="
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "INCLUDE=%CONDA_PREFIX%\Library\include;%INCLUDE%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
ninja -C build/cp312 -j2 src/sage/groups/perm_gps/permgroup_element.cp312-win_amd64.pyd src/sage/groups/perm_gps/partn_ref2/refinement_generic.cp312-win_amd64.pyd > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_gap_pyd4.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_gap_pyd4.log
