@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\singular-port\install\lib;%PATH%"
cd /d D:\sn\singular-port\install\bin
Singular.exe -q "D:/sn/singular-port/sing_tiny.g" > D:\sn\singular-port\sing_tiny_out.log 2>&1
echo TINY_RC=%ERRORLEVEL% >> D:\sn\singular-port\sing_tiny_out.log
