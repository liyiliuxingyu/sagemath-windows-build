@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\conda_fetch.py "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl" ecl > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_ecl.log 2>&1
echo ECL=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_ecl.log
Get-Content D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_ecl.log -Encoding UTF8 | Select-Object -Last 3
