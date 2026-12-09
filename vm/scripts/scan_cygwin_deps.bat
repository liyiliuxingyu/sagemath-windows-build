@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\singular-port
python -u scan_cygwin_deps.py > D:\sn\singular-port\cygwin_scan.log 2>&1
echo SCAN_RC=%ERRORLEVEL% >> D:\sn\singular-port\cygwin_scan.log
