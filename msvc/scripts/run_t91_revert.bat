@echo off
set "W=D:\sn\winports\gap-msvc"
set "G=D:\sn\sage-10.10\build\cp312\src\sage\libs\gap"
set "R=D:\sn\winports\gap\runtime\opt\gap-4.16.1"
if exist "%W%\libgap.dll.preT91" copy /Y "%W%\libgap.dll.preT91" "%W%\libgap.dll" >nul
if exist "%G%\libgap.dll.preT91" copy /Y "%G%\libgap.dll.preT91" "%G%\libgap.dll" >nul
if exist "%R%\libgap.dll.preT91" copy /Y "%R%\libgap.dll.preT91" "%R%\libgap.dll" >nul
if exist "%G%\sage_gap_shim.dll" del /Q "%G%\sage_gap_shim.dll"
if exist "D:\sn\singular-port\sage_gap_shim.dll" del /Q "D:\sn\singular-port\sage_gap_shim.dll"
if exist "D:\sn\singular-port\sage_gap_shim.lib" del /Q "D:\sn\singular-port\sage_gap_shim.lib"
echo restored preT91 dlls and removed shim
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -m mesonbuild.mesonmain setup --reconfigure build/cp312 > D:\sn\singular-port\t91_revert_reconfig.log 2>&1
echo RECONF=%ERRORLEVEL% >> D:\sn\singular-port\t91_revert_reconfig.log
set "G=build\cp312\src\sage\libs\gap"
del /Q "%G%\element.cp312-win_amd64.pyd" "%G%\libgap.cp312-win_amd64.pyd" "%G%\util.cp312-win_amd64.pyd" 2>nul
ninja -C build/cp312 "src/sage/libs/gap/element.cp312-win_amd64.pyd" "src/sage/libs/gap/libgap.cp312-win_amd64.pyd" "src/sage/libs/gap/util.cp312-win_amd64.pyd" > D:\sn\singular-port\t91_revert_build.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t91_revert_build.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
echo attempt 1
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
echo RC1=%ERRORLEVEL%
echo attempt 2
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
echo RC2=%ERRORLEVEL%