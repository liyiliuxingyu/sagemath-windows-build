@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -c "import time; t=time.time(); import sage.all; print('sage.all:', round(time.time()-t,1))" > D:\sn\singular-port\import_fast_test.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\import_fast_test.log
