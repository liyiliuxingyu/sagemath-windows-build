@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
python -u D:\sn\singular-port\test_cmd_quoting2.py > D:\sn\singular-port\cmd_quoting2.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\cmd_quoting2.log
