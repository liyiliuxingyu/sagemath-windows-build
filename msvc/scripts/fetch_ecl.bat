@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
python D:\sn\singular-port\conda_fetch.py "D:\sn\winports\ecl" ecl > D:\sn\singular-port\fetch_ecl.log 2>&1
echo ECL=%ERRORLEVEL% >> D:\sn\singular-port\fetch_ecl.log
Get-Content D:\sn\singular-port\fetch_ecl.log -Encoding UTF8 | Select-Object -Last 3
