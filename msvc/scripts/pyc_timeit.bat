@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
python -m py_compile "D:\sn\sage-10.10\src\sage\misc\sage_timeit.py" > D:\sn\singular-port\pyc_timeit.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\pyc_timeit.log
