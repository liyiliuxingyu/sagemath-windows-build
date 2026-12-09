@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/structure --timeout 600 --tag batch2 > D:\sn\singular-port\t51_batch2.log 2>&1
echo T51B2_RC=%ERRORLEVEL% >> D:\sn\singular-port\t51_batch2.log
