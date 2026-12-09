@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\singular-port\install\lib;%PATH%"
cd /d D:\sn\singular-port\install\bin
Singular.exe -q "D:/sn/singular-port/sing_factor.g" > D:\sn\singular-port\sing_factor_out2.log 2>&1
echo SING2_RC=%ERRORLEVEL% >> D:\sn\singular-port\sing_factor_out2.log
