@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_factor_restored2.py > D:\sn\singular-port\factor_restored2.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\factor_restored2.log
