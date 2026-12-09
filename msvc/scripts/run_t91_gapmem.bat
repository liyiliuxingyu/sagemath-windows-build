@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === SAGE_GAP_MEMORY=16m ===
set "SAGE_GAP_MEMORY=16m"
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
echo RC=%ERRORLEVEL%
echo === SAGE_GAP_MEMORY=256m ===
set "SAGE_GAP_MEMORY=256m"
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
echo RC=%ERRORLEVEL%
echo === SAGE_GAP_MEMORY unset ===
set "SAGE_GAP_MEMORY="
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
echo RC=%ERRORLEVEL%