@echo off
copy /Y "D:\sn\winports\gap\include\gap\config.h" "D:\sn\winports\gap\include\gap\config.h.cygwin.bak" >nul
copy /Y "D:\sn\winports\gap-msvc\build\config.h" "D:\sn\winports\gap\include\gap\config.h" >nul
echo config swapped
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
set "G=build\cp312\src\sage\libs\gap"
del /Q "%G%\element.cp312-win_amd64.pyd" "%G%\libgap.cp312-win_amd64.pyd" "%G%\util.cp312-win_amd64.pyd" 2>nul
ninja -C build/cp312 "src/sage/libs/gap/element.cp312-win_amd64.pyd" "src/sage/libs/gap/libgap.cp312-win_amd64.pyd" "src/sage/libs/gap/util.cp312-win_amd64.pyd" > D:\sn\singular-port\t91_cfgfix_build.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t91_cfgfix_build.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
echo === GAP first use after config fix ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
echo RC1=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print(libgap.eval('2+3'))"
echo RC2=%ERRORLEVEL%