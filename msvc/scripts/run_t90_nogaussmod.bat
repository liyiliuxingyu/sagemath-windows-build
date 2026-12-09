@echo off
set D=D:\sn\winports\gap\runtime\opt\gap-4.16.1\pkg\gauss\bin\x86_64-pc-cygwin-default64-kv11
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d C:\
if exist "%D%\gauss.so" move /Y "%D%\gauss.so" "%D%\gauss.so.off" >nul
if exist "%D%\gauss.so.msvc" move /Y "%D%\gauss.so.msvc" "%D%\gauss.so.msvc.off" >nul
echo === 3 libgap imports with gauss module fully absent ===
for /L %%i in (1,1,3) do (
  "%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
  call echo RC=%%ERRORLEVEL%%
)
