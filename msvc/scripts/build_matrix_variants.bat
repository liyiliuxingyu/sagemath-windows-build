@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
set NINJA=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\ninja.EXE
%NINJA% -C build/cp312 -t targets all > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ninja_targets_all.txt 2>&1
%NINJA% -C build/cp312 src/sage/matrix/matrix_rational_sparse.cp312-win_amd64.pyd src/sage/matrix/matrix_modn_dense_float.cp312-win_amd64.pyd src/sage/matrix/matrix_modn_dense_double.cp312-win_amd64.pyd > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_matrix_variants.log 2>&1
echo MATRIX_BUILD_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_matrix_variants.log
