@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
python -u D:\sn\singular-port\test_ecl_dll.py > D:\sn\singular-port\test_ecl_dll.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_ecl_dll.log
