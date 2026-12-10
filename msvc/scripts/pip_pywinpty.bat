@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
python -m pip install --no-input pywinpty > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\pip_pywinpty.log 2>&1
echo PIP=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\pip_pywinpty.log
Get-Content D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\pip_pywinpty.log -Encoding UTF8 | Select-Object -Last 5
