@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_gap_lifecycle.py > D:\sn\singular-port\gap_lifecycle.log 2>&1
echo LIFE1_RC=%ERRORLEVEL% >> D:\sn\singular-port\gap_lifecycle.log
python -u D:\sn\singular-port\test_gap_pexpect_lifecycle.py > D:\sn\singular-port\gap_pexpect_lifecycle.log 2>&1
echo LIFE2_RC=%ERRORLEVEL% >> D:\sn\singular-port\gap_pexpect_lifecycle.log
