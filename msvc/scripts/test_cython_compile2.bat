@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -c "from sage.misc.cython import cython_compile; cython_compile('cpdef test_funct(x): return -x'); print('CYTHON_OK')" > D:\sn\singular-port\test_cython_compile2.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_cython_compile2.log
