@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\singular-port
python -u conda_fetch.py D:\sn\winports\lrslib lrslib > D:\sn\singular-port\t55_lrslib_fetch.log 2>&1
echo FETCH_RC=%ERRORLEVEL% >> D:\sn\singular-port\t55_lrslib_fetch.log
dir D:\sn\winports\lrslib\Library\bin >> D:\sn\singular-port\t55_lrslib_fetch.log 2>&1
