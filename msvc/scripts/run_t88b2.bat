@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t88b_imr.py > D:\sn\singular-port\t88b_imr2.log 2>&1
echo IMR=%ERRORLEVEL% >> D:\sn\singular-port\t88b_imr2.log
python -X faulthandler -u D:\sn\singular-port\t88b_ffb.py > D:\sn\singular-port\t88b_ffb2.log 2>&1
echo FFB=%ERRORLEVEL% >> D:\sn\singular-port\t88b_ffb2.log
