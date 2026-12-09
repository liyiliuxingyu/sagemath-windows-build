@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\t60_verify_flint.py > D:\sn\singular-port\t60_verify_flint.log 2>&1
echo VF_RC=%ERRORLEVEL% >> D:\sn\singular-port\t60_verify_flint.log
sage -t --serial src/sage/interfaces/gap.py > D:\sn\singular-port\t60_gap_dt2.log 2>&1
echo GAPDT=%ERRORLEVEL% >> D:\sn\singular-port\t60_gap_dt2.log
