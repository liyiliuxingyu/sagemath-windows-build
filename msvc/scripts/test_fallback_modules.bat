@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_fallback_modules.py > D:\sn\singular-port\fallback_modules.log 2>&1
echo FB_RC=%ERRORLEVEL% >> D:\sn\singular-port\fallback_modules.log
