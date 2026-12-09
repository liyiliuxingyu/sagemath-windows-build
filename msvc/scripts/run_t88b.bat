@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t88b_eb.py > D:\sn\singular-port\t88b_eb.log 2>&1
echo C_eb=%ERRORLEVEL% >> D:\sn\singular-port\t88b_eb.log
python -X faulthandler -u D:\sn\singular-port\t88b_ffb.py > D:\sn\singular-port\t88b_ffb.log 2>&1
echo C_ffb=%ERRORLEVEL% >> D:\sn\singular-port\t88b_ffb.log
python -X faulthandler -u D:\sn\singular-port\t88b_imr.py > D:\sn\singular-port\t88b_imr.log 2>&1
echo C_imr=%ERRORLEVEL% >> D:\sn\singular-port\t88b_imr.log