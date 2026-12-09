@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\sn\sage-10.10
D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\ninja.EXE -C build/cp312 src/sage/matrix/matrix_rational_sparse.cp312-win_amd64.pyd > D:\sn\singular-port\build_matratsparse.log 2>&1
echo NINJA_RC=%ERRORLEVEL% >> D:\sn\singular-port\build_matratsparse.log
