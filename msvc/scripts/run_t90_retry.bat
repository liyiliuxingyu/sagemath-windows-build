@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
echo === attempt 1 ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('ok1', flush=True)"
echo A1=%ERRORLEVEL%
echo === attempt 2 ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('ok2', flush=True)"
echo A2=%ERRORLEVEL%
echo === attempt 3 (verbose python) ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.libs.gap.libgap as g; print('ok3', flush=True)"
echo A3=%ERRORLEVEL%
