@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "W=D:\sn\winports\gap-msvc"
set "G=D:\sn\sage-10.10\build\cp312\src\sage\libs\gap"
set "R=D:\sn\winports\gap\runtime\opt\gap-4.16.1"
echo === regenerate import lib from new def ===
lib /nologo /def:"%W%\gap_native_exact.def" /MACHINE:X64 /OUT:"%W%\libgap.lib.new" > D:\sn\singular-port\t91_newlib.log 2>&1
echo LIB_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_newlib.log
if exist "%W%\libgap.lib.new" copy /Y "%W%\libgap.lib.new" "%W%\libgap.lib" >nul
if exist "%W%\libgap.lib.new" del /Q "%W%\libgap.lib.new"
echo === copy new dll ===
copy /Y "%W%\libgap.dll" "%G%\libgap.dll" >nul
copy /Y "%W%\libgap.dll" "%R%\libgap.dll" >nul
echo copies done
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
powershell -NoProfile -Command "Get-ChildItem -Path build\cp312\src\sage\libs\gap\*.pyd.p -Recurse -Include *.obj -ErrorAction SilentlyContinue | Remove-Item -Force"
ninja -C build/cp312 "src/sage/libs/gap/element.cp312-win_amd64.pyd" "src/sage/libs/gap/libgap.cp312-win_amd64.pyd" "src/sage/libs/gap/util.cp312-win_amd64.pyd" > D:\sn\singular-port\t91_newkernel_pydbuild.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t91_newkernel_pydbuild.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
echo === GAP first use with rebuilt kernel ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
echo RC1=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print(libgap.eval('2+3'))"
echo RC2=%ERRORLEVEL%