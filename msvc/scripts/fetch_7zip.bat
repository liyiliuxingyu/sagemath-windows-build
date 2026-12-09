@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
python D:\sn\singular-port\conda_fetch.py "D:\sn\winports\7zip" 7zip > D:\sn\singular-port\fetch_7zip.log 2>&1
echo SEVENZIP=%ERRORLEVEL% >> D:\sn\singular-port\fetch_7zip.log
Get-Content D:\sn\singular-port\fetch_7zip.log -Encoding UTF8 | Select-Object -Last 3
