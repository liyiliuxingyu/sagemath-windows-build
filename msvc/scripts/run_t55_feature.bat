@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_t55_feature.py > D:\sn\singular-port\t55_feature.log 2>&1
echo T55F_RC=%ERRORLEVEL% >> D:\sn\singular-port\t55_feature.log
