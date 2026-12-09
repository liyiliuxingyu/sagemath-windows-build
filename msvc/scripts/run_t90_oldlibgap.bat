@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d C:\
set "G=D:\sn\sage-10.10\build\cp312\src\sage\libs\gap"
set "W=D:\sn\winports\gap-msvc"
set "R=D:\sn\winports\gap\runtime\opt\gap-4.16.1"
copy /Y "%G%\libgap.dll" "%G%\libgap.dll.relink" >nul
copy /Y "%W%\libgap.dll" "%W%\libgap.dll.relink" >nul
copy /Y "%G%\libgap.dll.bak" "%G%\libgap.dll" >nul
copy /Y "%G%\libgap.dll.bak" "%W%\libgap.dll" >nul
copy /Y "%G%\libgap.dll.bak" "%R%\libgap.dll" >nul
echo === 4 libgap imports with old libgap.dll ===
for /L %%i in (1,1,4) do (
  "%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
  call echo RC=%%ERRORLEVEL%%
)
