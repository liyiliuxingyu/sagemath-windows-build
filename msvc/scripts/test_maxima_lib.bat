@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\sage-10.10
if not exist "D:\sn\winports\maxima\userdir" mkdir "D:\sn\winports\maxima\userdir"
python -u D:\sn\singular-port\test_maxima_lib.py > D:\sn\singular-port\test_maxima_lib.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_maxima_lib.log
