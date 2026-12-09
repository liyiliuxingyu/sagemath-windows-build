@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\singular-port
python fflas_srclist.py > fflas_srclist.log 2>&1
type fflas_srclist.log