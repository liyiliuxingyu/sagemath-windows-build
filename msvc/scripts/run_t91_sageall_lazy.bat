@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === sage.all import x2 (lazy GAP init) ===
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print('sage.all ok')"
echo RC1=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print('sage.all ok', factor(123456))"
echo RC2=%ERRORLEVEL%