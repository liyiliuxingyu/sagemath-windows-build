@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t71_kernel_test.py > D:\sn\singular-port\t71_kernel.log 2>&1
echo K=%ERRORLEVEL% >> D:\sn\singular-port\t71_kernel.log
