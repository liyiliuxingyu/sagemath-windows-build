@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\flint_factor_debug.py > D:\sn\singular-port\flint_factor_debug.log 2>&1
echo FD_RC=%ERRORLEVEL% >> D:\sn\singular-port\flint_factor_debug.log
