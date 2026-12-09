@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\t60_verify_seed.py > D:\sn\singular-port\t60_verify_seed.log 2>&1
echo VS_RC=%ERRORLEVEL% >> D:\sn\singular-port\t60_verify_seed.log
sage -t --serial src/sage/interfaces/gap.py > D:\sn\singular-port\t60_gap_dt.log 2>&1
echo GAPDT=%ERRORLEVEL% >> D:\sn\singular-port\t60_gap_dt.log
