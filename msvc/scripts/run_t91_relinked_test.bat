@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === relinked pyds import attempt 1 ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
echo RC1=%ERRORLEVEL%
echo === attempt 2 ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
echo RC2=%ERRORLEVEL%
echo === attempt 3 ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
echo RC3=%ERRORLEVEL%