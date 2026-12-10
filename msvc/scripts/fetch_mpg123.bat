@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
python D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\conda_fetch.py "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ffmpeg" mpg123 > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_mpg123.log 2>&1
echo MPG123=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_mpg123.log
Get-Content D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\fetch_mpg123.log -Encoding UTF8 | Select-Object -Last 3
