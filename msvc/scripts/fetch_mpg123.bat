@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
python D:\sn\singular-port\conda_fetch.py "D:\sn\winports\ffmpeg" mpg123 > D:\sn\singular-port\fetch_mpg123.log 2>&1
echo MPG123=%ERRORLEVEL% >> D:\sn\singular-port\fetch_mpg123.log
Get-Content D:\sn\singular-port\fetch_mpg123.log -Encoding UTF8 | Select-Object -Last 3
