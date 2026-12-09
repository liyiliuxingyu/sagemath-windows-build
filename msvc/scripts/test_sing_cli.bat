@echo off
set "PATH=D:\sn\singular-port\install\lib;%PATH%"
cd /d D:\sn\singular-port\install\bin
Singular.exe -q "D:/sn/singular-port/sing_factor.g" > D:\sn\singular-port\sing_factor_out.log 2>&1
echo SING_RC=%ERRORLEVEL% >> D:\sn\singular-port\sing_factor_out.log
