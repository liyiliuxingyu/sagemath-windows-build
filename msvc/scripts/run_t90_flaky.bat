@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === plain util x2 ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.util; print('ok')" 2>&1
echo P1=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.util; print('ok')" 2>&1
echo P2=%ERRORLEVEL%
echo === verbose util x2 ===
"%CONDA_PREFIX%\python.exe" -v -c "import sage.libs.gap.util; print('ok')" >nul 2>&1
echo V1=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -v -c "import sage.libs.gap.util; print('ok')" >nul 2>&1
echo V2=%ERRORLEVEL%
