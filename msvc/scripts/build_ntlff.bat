@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "INCLUDE=%CONDA_PREFIX%\Library\include;%INCLUDE%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
ninja -C build/cp312 -j 2 "src/sage/rings/finite_rings/element_ntl_gf2e.cp312-win_amd64.pyd" "src/sage/rings/finite_rings/residue_field_ntl_gf2e.cp312-win_amd64.pyd" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_ntlff5.log" 2>&1
echo NINJA_EXIT=%ERRORLEVEL%
