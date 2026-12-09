@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\winports\gap-msvc
python -u D:\sn\singular-port\smoke_native_libgap.py > D:\sn\singular-port\smoke_native_libgap.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\smoke_native_libgap.log
