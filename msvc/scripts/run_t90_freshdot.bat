@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
echo === fresh DOT_SAGE import ===
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot2"
if exist "%DOT_SAGE%" rmdir /s /q "%DOT_SAGE%"
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print(3+3)"
echo FRESH_RC=%ERRORLEVEL%
echo === standard temp DOT_SAGE import ===
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print(4+4)"
echo STD_RC=%ERRORLEVEL%
