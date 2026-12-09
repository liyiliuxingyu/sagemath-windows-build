@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\sage-10.10
python -c "from sage.env import cython_aliases; a=cython_aliases(); print('aliases:', len(a))" > D:\sn\singular-port\test_cython_aliases2.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_cython_aliases2.log
sage -t --serial src/sage/misc/flatten.py > D:\sn\singular-port\test_flatten_doctest.log 2>&1
echo FLATTEN_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_flatten_doctest.log
