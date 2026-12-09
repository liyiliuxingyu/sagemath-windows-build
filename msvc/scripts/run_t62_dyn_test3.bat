@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cmd /c D:\sn\singular-port\build_hello_win.bat
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\t62_test_dyn2.py > D:\sn\singular-port\t62_dyn_test3.log 2>&1
echo T623_RC=%ERRORLEVEL% >> D:\sn\singular-port\t62_dyn_test3.log
