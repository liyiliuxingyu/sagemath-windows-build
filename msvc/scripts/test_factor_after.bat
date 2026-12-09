@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\singular-port\install\lib;%PATH%"
cd /d D:\sn\singular-port\install\bin
Singular.exe -q "D:/sn/singular-port/sing_factor_after.g" > D:\sn\singular-port\sing_factor_after.log 2>&1
echo SING_RC=%ERRORLEVEL% >> D:\sn\singular-port\sing_factor_after.log
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_factor_after.py > D:\sn\singular-port\factor_after_sage.log 2>&1
echo SAGE_RC=%ERRORLEVEL% >> D:\sn\singular-port\factor_after_sage.log
