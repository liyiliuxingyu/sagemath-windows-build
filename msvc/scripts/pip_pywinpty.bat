@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
python -m pip install --no-input pywinpty > D:\sn\singular-port\pip_pywinpty.log 2>&1
echo PIP=%ERRORLEVEL% >> D:\sn\singular-port\pip_pywinpty.log
Get-Content D:\sn\singular-port\pip_pywinpty.log -Encoding UTF8 | Select-Object -Last 5
