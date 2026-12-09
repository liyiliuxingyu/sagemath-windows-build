@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/misc/cachefunc.pyx > D:\sn\singular-port\test_cachefunc_doctest3.log 2>&1
echo CACHEFUNC_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_cachefunc_doctest3.log
sage -t --serial src/sage/misc/flatten.py src/sage/misc/prandom.py src/sage/misc/misc.py src/sage/misc/sage_ostools.py > D:\sn\singular-port\test_batch_small.log 2>&1
echo SMALL_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_batch_small.log
