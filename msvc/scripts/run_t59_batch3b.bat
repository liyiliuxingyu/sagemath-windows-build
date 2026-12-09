@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/rings --timeout 900 --tag batch3 > D:\sn\singular-port\t59_batch3b.log 2>&1
echo T59B3B_RC=%ERRORLEVEL% >> D:\sn\singular-port\t59_batch3b.log
