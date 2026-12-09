@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\sage-10.10
python -c "from sage.env import cython_aliases; a=cython_aliases(); print('aliases:', len(a)); print('NTL:', a.get('NTL_LIBRARIES'))" > D:\sn\singular-port\test_cython_aliases.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_cython_aliases.log
sage -t --serial src/sage/misc/cachefunc.pyx > D:\sn\singular-port\test_cachefunc_doctest.log 2>&1
echo CACHEFUNC_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_cachefunc_doctest.log
