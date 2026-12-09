@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/misc/prandom.py > D:\sn\singular-port\t51_sage_t.log 2>&1
echo SAGE_T_RC=%ERRORLEVEL% >> D:\sn\singular-port\t51_sage_t.log
python -m sage.doctest --serial src/sage/misc/prandom.py > D:\sn\singular-port\t51_py_m.log 2>&1
echo PY_M_RC=%ERRORLEVEL% >> D:\sn\singular-port\t51_py_m.log
