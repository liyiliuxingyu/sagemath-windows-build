@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === libgap first use retest x3 ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
echo RC1=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('2+2'))"
echo RC2=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print('sage.all ok'); print(libgap.eval('3+3'))"
echo RC3=%ERRORLEVEL%