@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\singular-port
python append127.py > append127.log 2>&1
python docs_t90_update.py >> append127.log 2>&1
type append127.log
