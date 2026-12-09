@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/matrix --timeout 900 --tag batch4 >> D:\sn\singular-port\t59_batch4.log 2>&1
echo B4_RC=%ERRORLEVEL% >> D:\sn\singular-port\t59_batch4.log
