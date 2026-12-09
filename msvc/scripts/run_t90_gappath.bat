@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
echo === import sage.all WITH gap-msvc PATH ===
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print(2+2)"
echo WITHGAP_RC=%ERRORLEVEL%
