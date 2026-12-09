@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_factor_retry.py > D:\sn\singular-port\factor_retry_test.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\factor_retry_test.log
