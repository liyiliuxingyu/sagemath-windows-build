@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/structure/category_object.pyx --timeout 120 --tag timeouttest > D:\sn\singular-port\t51_timeout_test.log 2>&1
echo TT_RC=%ERRORLEVEL% >> D:\sn\singular-port\t51_timeout_test.log
