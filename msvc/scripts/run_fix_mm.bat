@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/arith/multi_modular.cp312-win_amd64.pyd" > D:\sn\singular-port\fix_mm_build.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\fix_mm_build.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; from sage.arith.multi_modular import MultiModularBasis; p=3037000493; mm=MultiModularBasis([p]); print('prod:', mm.prod()); K=CyclotomicField(4); A=matrix(K,[[0,1],[-1,0]]); print('charpoly:', A.charpoly()); print('diag:', A.is_diagonalizable())" > D:\sn\singular-port\fix_mm_test.log 2>&1
echo TEST_RC=%ERRORLEVEL% >> D:\sn\singular-port\fix_mm_test.log
type D:\sn\singular-port\fix_mm_build.log | findstr /C:"error" /C:"NINJA="
type D:\sn\singular-port\fix_mm_test.log