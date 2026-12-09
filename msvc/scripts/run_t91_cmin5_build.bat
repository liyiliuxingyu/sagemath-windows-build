@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PYROOT=%CONDA_PREFIX%"
set "GAPLIBS=D:\sn\winports\gap-msvc"
set "GAPHDR=D:\sn\winports\gap\include"
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/libs/gap/util.cp312-win_amd64.pyd" > D:\sn\singular-port\t91_cmin5_utilbuild.log 2>&1
echo NINJA_UTIL=%ERRORLEVEL% >> D:\sn\singular-port\t91_cmin5_utilbuild.log
cd /d D:\sn\singular-port
"%PYROOT%\Scripts\cython.exe" t91_cmin5.pyx -o t91_cmin5.c > t91_cmin5_cython.log 2>&1
echo CYTHON_RC=%ERRORLEVEL% >> t91_cmin5_cython.log
cl /nologo /LD /MD /O2 /w /FI"D:\sn\singular-port\gap_msvc_compat.h" /I "%PYROOT%\include" /I "D:\sn\singular-port" /I "%GAPHDR%" /I "%GAPHDR%\gap" t91_cmin5.c /link /LIBPATH:"%GAPLIBS%" libgap.lib /LIBPATH:"%PYROOT%\libs" python312.lib /OUT:t91_cmin5.pyd > t91_cmin5_build.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> t91_cmin5_build.log