@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
echo GAP_PREFIX=[%GAP_PREFIX%]
echo GAP_RUNTIME_BIN=[%GAP_RUNTIME_BIN%]
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === import with env activation ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.util; print('util ok')"
echo A=%ERRORLEVEL%
echo === explicit GAP vars + import ===
set "GAP_PREFIX=D:\sn\winports\gap\runtime\opt\gap-4.16.1"
set "GAP_RUNTIME_BIN=D:\sn\winports\gap\runtime\bin"
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.util; print('util ok')"
echo B=%ERRORLEVEL%
