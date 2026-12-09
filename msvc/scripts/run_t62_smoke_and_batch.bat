@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\t62_smoke.py > D:\sn\singular-port\t62_smoke.log 2>&1
echo SMOKE_RC=%ERRORLEVEL% >> D:\sn\singular-port\t62_smoke.log
cd /d D:\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/rings --timeout 900 --tag batch3 >> D:\sn\singular-port\t59_batch3c.log 2>&1
echo B3C_RC=%ERRORLEVEL% >> D:\sn\singular-port\t59_batch3c.log
