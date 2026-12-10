@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\conda_fetch.py "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\7zip" 7zip > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_7zip.log 2>&1
echo SEVENZIP=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_7zip.log
Get-Content D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_7zip.log -Encoding UTF8 | Select-Object -Last 3
