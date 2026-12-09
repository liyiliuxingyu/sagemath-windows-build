@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d C:\
echo === import libgap from C:\ ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.libs.gap.libgap as g; print('libgap ok', g.eval('1+1'))"
echo IMP_RC=%ERRORLEVEL%
echo === portable launcher from simulated root ===
cd /d D:\sn\portable-test\singular-port
call D:\sn\portable-test\singular-port\portable_sage.bat --version
echo VER_RC=%ERRORLEVEL%
call D:\sn\portable-test\singular-port\portable_sage.bat -c "from sage.all import *; print(factor(2**64-1))"
echo COMP_RC=%ERRORLEVEL%
