@echo off
$d = 0
@echo off
set "D=D:\sn\winports\gap\runtime\opt\gap-4.16.1\pkg\gauss\bin\x86_64-pc-cygwin-default64-kv11"
if exist "%D%\gauss.so.msvc" if not exist "%D%\gauss.so" move "%D%\gauss.so.msvc" "%D%\gauss.so"
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
echo === import libgap with gauss.so restored ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
echo RC=%ERRORLEVEL%
