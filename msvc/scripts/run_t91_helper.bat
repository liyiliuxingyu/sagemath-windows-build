@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PYROOT=%CONDA_PREFIX%"
set "GAPLIBS=D:\sn\winports\gap-msvc"
set "GAPHDR=D:\sn\winports\gap\include"
set "OUT=D:\sn\sage-10.10\build\cp312\src\sage\libs\gap"
cd /d D:\sn\singular-port
"%PYROOT%\Scripts\cython.exe" _gap_native_init.pyx -o _gap_native_init.c > t91_helper_cython.log 2>&1
echo CYTHON_RC=%ERRORLEVEL% >> t91_helper_cython.log
cl /nologo /LD /MD /O2 /w /FI"D:\sn\singular-port\gap_msvc_compat.h" /I "%PYROOT%\include" /I "D:\sn\singular-port" /I "%GAPHDR%" /I "%GAPHDR%\gap" _gap_native_init.c /link /LIBPATH:"%GAPLIBS%" libgap.lib /LIBPATH:"%PYROOT%\libs" python312.lib /OUT:"%OUT%\_gap_native_init.pyd" > t91_helper_build.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> t91_helper_build.log
copy /Y "%GAPLIBS%\libgap.dll" "%OUT%\libgap.dll" >nul
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/libs/gap/util.cp312-win_amd64.pyd" "src/sage/libs/gap/libgap.cp312-win_amd64.pyd" > D:\sn\singular-port\t91_helper_utilbuild.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t91_helper_utilbuild.log
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
echo === GAP first use via helper ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
echo RC1=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print(libgap.eval('2+3'))"
echo RC2=%ERRORLEVEL%