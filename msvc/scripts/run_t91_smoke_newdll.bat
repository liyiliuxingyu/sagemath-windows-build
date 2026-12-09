@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\singular-port
"%CONDA_PREFIX%\python.exe" -X faulthandler -u smoke_native_libgap.py > D:\sn\singular-port\t91_smoke_newdll.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_smoke_newdll.log