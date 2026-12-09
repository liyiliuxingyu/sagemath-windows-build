@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t82_ctypes_mzd.py > D:\sn\singular-port\t82_ctypes_mzd.log 2>&1
echo CZ=%ERRORLEVEL% >> D:\sn\singular-port\t82_ctypes_mzd.log
