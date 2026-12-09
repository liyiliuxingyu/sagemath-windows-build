@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === sage.all x2 after kernel rebuild ===
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print('sage.all ok', factor(123456))"
echo ALL1=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print('sage.all ok')"
echo ALL2=%ERRORLEVEL%
echo === libgap import (lazy) ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('import ok')"
echo IMP=%ERRORLEVEL%
call "D:\sn\singular-port\run_ci.bat" --with-check-final > D:\sn\singular-port\t91_kernel_ci.log 2>&1
echo CI_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_kernel_ci.log
type D:\sn\singular-port\t91_kernel_ci.log | findstr /C:"CI:" /C:"CI_RC"