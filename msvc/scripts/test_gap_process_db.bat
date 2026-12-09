@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_gap_process_db.py > D:\sn\singular-port\gap_process_db.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\gap_process_db.log
type D:\sn\singular-port\exec_dbg.txt >> D:\sn\singular-port\gap_process_db.log 2>&1
