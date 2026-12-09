@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\probe_features.py > D:\sn\singular-port\probe_features.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\probe_features.log
