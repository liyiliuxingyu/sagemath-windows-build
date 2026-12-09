@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
set "G=D:\sn\sage-10.10\build\cp312\src\sage\libs\gap"
if exist "%G%\libgmp-10.dll" move /Y "%G%\libgmp-10.dll" "%G%\libgmp-10.dll.bak2" >nul
echo === import libgap without sibling libgmp-10.dll ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
echo RC=%ERRORLEVEL%
if exist "%G%\libgmp-10.dll.bak2" move /Y "%G%\libgmp-10.dll.bak2" "%G%\libgmp-10.dll" >nul
echo restored