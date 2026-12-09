@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
echo === import from C:\ (wrong cwd) ===
cd /d C:\
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
echo WRONG_CWD_RC=%ERRORLEVEL%
echo === import from D:\sn\sage-10.10 (right cwd) ===
cd /d D:\sn\sage-10.10
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
echo RIGHT_CWD_RC=%ERRORLEVEL%
echo === portable launcher with cwd sage root ===
call D:\sn\portable-test\singular-port\portable_sage.bat --version
echo PL_RC=%ERRORLEVEL%
