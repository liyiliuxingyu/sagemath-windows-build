@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\t68_verify.py > D:\sn\singular-port\t68_verify.log 2>&1
echo T68V_RC=%ERRORLEVEL% >> D:\sn\singular-port\t68_verify.log
sage -t --serial src/sage/interfaces/gap.py > D:\sn\singular-port\t68_gap_dt.log 2>&1
echo GAPDT=%ERRORLEVEL% >> D:\sn\singular-port\t68_gap_dt.log
cd /d D:\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/rings --timeout 900 --tag batch3 >> D:\sn\singular-port\t59_batch3d.log 2>&1
echo B3D_RC=%ERRORLEVEL% >> D:\sn\singular-port\t59_batch3d.log
