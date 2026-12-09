@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d "D:\sn\winports\gap\runtime\opt\gap-4.16.1"
gap.exe -q -b "D:\sn\singular-port\t89_gauss_native.g" > D:\sn\singular-port\t89_gauss_native.log 2>&1
echo NATIVE=%ERRORLEVEL% >> D:\sn\singular-port\t89_gauss_native.log
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t89_gauss_libgap.py > D:\sn\singular-port\t89_gauss_libgap.log 2>&1
echo LIBGAP=%ERRORLEVEL% >> D:\sn\singular-port\t89_gauss_libgap.log
