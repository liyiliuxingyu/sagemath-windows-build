@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === cysignals alone ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import cysignals; print('cysignals ok')"
echo CYS=%ERRORLEVEL%
echo === sage.all ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "from sage.all import *; print('sage.all ok')"
echo ALL=%ERRORLEVEL%
echo === sage.structure.element ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.structure.element; print('element ok')"
echo E=%ERRORLEVEL%
