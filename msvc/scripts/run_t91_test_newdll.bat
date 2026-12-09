@echo off
set "W=D:\sn\winports\gap-msvc"
set "G=D:\sn\sage-10.10\build\cp312\src\sage\libs\gap"
set "R=D:\sn\winports\gap\runtime\opt\gap-4.16.1"
copy /Y "%W%\libgap.dll" "%G%\libgap.dll" >nul
copy /Y "%W%\libgap.dll" "%R%\libgap.dll" >nul
set "G=%G%"
echo === hash of new dll ===
powershell -NoProfile -Command "(Get-FileHash $env:G\libgap.dll -Algorithm SHA256).Hash"
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === canary libgap imports x3 ===
for /L %%i in (1,1,3) do (
  "%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
  call echo RC=%%ERRORLEVEL%%
)
echo === smoke ===
cd /d D:\sn\singular-port
"%CONDA_PREFIX%\python.exe" -X faulthandler -u smoke_native_libgap.py 2>&1 | findstr /C:"GAP_INIT_OK" /C:"DONE" /C:"eval"
echo SMOKE_RC=%ERRORLEVEL%