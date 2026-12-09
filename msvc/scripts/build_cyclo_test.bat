@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
set NINJA=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\ninja.EXE
%NINJA% -C build/cp312 src/sage/matrix/matrix_cyclo_dense.cp312-win_amd64.pyd > D:\sn\singular-port\build_cyclo.log 2>&1
echo CYCLO_BUILD_RC=%ERRORLEVEL% >> D:\sn\singular-port\build_cyclo.log
python -c "import sage.matrix.matrix_cyclo_dense; print('cyclo import OK')" > D:\sn\singular-port\cyclo_import_after.log 2>&1
echo CYCLO_IMPORT_RC=%ERRORLEVEL% >> D:\sn\singular-port\cyclo_import_after.log
python -c "from sage.modular.modsym.modsym import ModularSymbols; M = ModularSymbols(1,12); print('ModularSymbols OK', M.dimension())" > D:\sn\singular-port\modsym_test.log 2>&1
echo MODSYM_RC=%ERRORLEVEL% >> D:\sn\singular-port\modsym_test.log
