@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
set "PYTHONPATH=D:\sn\singular-port\t91trace"
cd /d D:\sn\sage-10.10
del /Q D:\sn\singular-port\t91_import_trace.log 2>nul
"%CONDA_PREFIX%\python.exe" -c "import sage.all; print('sage.all ok')" >nul 2>&1
echo RC=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -c "import sage.all; print('sage.all ok')"
echo RC2=%ERRORLEVEL%