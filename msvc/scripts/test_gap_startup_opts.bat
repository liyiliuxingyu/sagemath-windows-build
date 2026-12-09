@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_gap_startup_opts.py > D:\sn\singular-port\gap_startup_opts.log 2>&1
echo OPTS_RC=%ERRORLEVEL% >> D:\sn\singular-port\gap_startup_opts.log
