@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "INCLUDE=%CONDA_PREFIX%\Library\include;%INCLUDE%"
call "D:\sn\singular-port\build_libpolys.bat" > "D:\sn\singular-port\b_lp.log" 2>&1
copy /Y "D:\sn\singular-port\libpolys\libpolys.lib" "D:\sn\singular-port\install\lib\libpolys.lib" >nul
call "D:\sn\singular-port\build_kernel.bat" > "D:\sn\singular-port\b_k.log" 2>&1
copy /Y "D:\sn\singular-port\kernel\libkernel.lib" "D:\sn\singular-port\install\lib\libkernel.lib" >nul
call "D:\sn\singular-port\build_singular_lib.bat" > "D:\sn\singular-port\b_s.log" 2>&1
copy /Y "D:\sn\singular-port\Singular\libSingular.lib" "D:\sn\singular-port\install\lib\libSingular.lib" >nul
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/libs/singular/singular.cp312-win_amd64.pyd" "src/sage/libs/singular/function.cp312-win_amd64.pyd" > "D:\sn\singular-port\b_relink.log" 2>&1
echo NINJA=%ERRORLEVEL%
set "MESONPY_EDITABLE_SKIP=D:\sn\sage-10.10\build\cp312"
set "PATH=%CONDA_PREFIX%\Library\bin;%PATH%"
python -u "D:\sn\singular-port\t3.py" 2>&1
echo PYEXIT=%ERRORLEVEL%
