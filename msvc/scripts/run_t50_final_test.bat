@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/interfaces/gap.py > D:\sn\singular-port\t50_gap_dt3.log 2>&1
echo GAPDT=%ERRORLEVEL% >> D:\sn\singular-port\t50_gap_dt3.log
python -u D:\sn\singular-port\test_factor_rate3.py > D:\sn\singular-port\factor_rate3.log 2>&1
echo RATE=%ERRORLEVEL% >> D:\sn\singular-port\factor_rate3.log
