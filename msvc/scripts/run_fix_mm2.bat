@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
ninja -C build/cp312 "src/sage/arith/multi_modular.cp312-win_amd64.pyd" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fix_mm2_build.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fix_mm2_build.log
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=300 src/sage/arith/multi_modular.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fix_mm2_dt.log 2>&1
echo DT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fix_mm2_dt.log
set "DOT_SAGE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-tmp-dot"
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; from sage.arith.multi_modular import MultiModularBasis; p=3037000493; mm=MultiModularBasis([p]); print('prod:', mm.prod()); K=CyclotomicField(4); A=matrix(K,[[0,1],[-1,0]]); print('charpoly:', A.charpoly()); print('diag:', A.is_diagonalizable())" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fix_mm2_test.log 2>&1
echo TEST=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fix_mm2_test.log