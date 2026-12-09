@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
echo === import sage.all WITHOUT DOT_SAGE ===
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print(1+1)"
echo NODOT_RC=%ERRORLEVEL%
echo === import sage.all WITH DOT_SAGE ===
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print(1+1)"
echo DOT_RC=%ERRORLEVEL%
echo === sage.cli version WITH DOT_SAGE ===
"%CONDA_PREFIX%\python.exe" -m sage.cli --version
echo CLI_RC=%ERRORLEVEL%
