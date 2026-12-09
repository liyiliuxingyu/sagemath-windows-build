@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -c "import sage.all; print('sage.all OK')" > D:\sn\singular-port\verify_restore.log 2>&1
echo IMPORT=%ERRORLEVEL% >> D:\sn\singular-port\verify_restore.log
python -c "from sage.all import *; R=PolynomialRing(QQ,'x,y'); x,y=R.gens(); print((x**2-y**2).factor())" >> D:\sn\singular-port\verify_restore.log 2>&1
echo FACT=%ERRORLEVEL% >> D:\sn\singular-port\verify_restore.log
