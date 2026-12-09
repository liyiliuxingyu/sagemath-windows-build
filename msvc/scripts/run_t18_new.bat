@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/misc/cachefunc.pyx src/sage/misc/functional.py src/sage/misc/prandom.py src/sage/misc/flatten.py src/sage/misc/misc.py src/sage/misc/sage_timeit.py src/sage/misc/lazy_attribute.pyx > D:\sn\singular-port\t18_new_batch1.log 2>&1
echo BATCH1_RC=%ERRORLEVEL% >> D:\sn\singular-port\t18_new_batch1.log
sage -t --serial src/sage/rings/rational.pyx src/sage/rings/integer_ring.pyx src/sage/rings/rational_field.py > D:\sn\singular-port\t18_new_batch2.log 2>&1
echo BATCH2_RC=%ERRORLEVEL% >> D:\sn\singular-port\t18_new_batch2.log
