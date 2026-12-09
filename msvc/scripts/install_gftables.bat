@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
python "D:\sn\singular-port\install_gftables.py" %* > D:\sn\singular-port\install_gftables.log 2>&1
echo GF_RC=%ERRORLEVEL% >> D:\sn\singular-port\install_gftables.log
type D:\sn\singular-port\install_gftables.log
