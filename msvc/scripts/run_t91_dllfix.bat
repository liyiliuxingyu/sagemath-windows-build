@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === 5 libgap imports with kept DLL handles ===
for /L %%i in (1,1,5) do (
  "%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
  call echo RC=%%ERRORLEVEL%%
)
echo === sage.all import ===
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print('sage.all ok', factor(2**64-1))"
echo ALL=%ERRORLEVEL%
