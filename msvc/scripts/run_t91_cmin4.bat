@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PYROOT=%CONDA_PREFIX%"
set "GAPLIBS=D:\sn\winports\gap-msvc"
set "GAPHDR=D:\sn\winports\gap\include"
cd /d D:\sn\singular-port
"%PYROOT%\Scripts\cython.exe" t91_cmin4.pyx -o t91_cmin4.c > t91_cmin4_cython.log 2>&1
echo CYTHON_RC=%ERRORLEVEL% >> t91_cmin4_cython.log
cl /nologo /LD /MD /O2 /w /FI"D:\sn\singular-port\gap_msvc_compat.h" /I "%PYROOT%\include" /I "D:\sn\singular-port" /I "%GAPHDR%" /I "%GAPHDR%\gap" t91_cmin4.c /link /LIBPATH:"%GAPLIBS%" libgap.lib /LIBPATH:"%PYROOT%\libs" python312.lib /OUT:t91_cmin4.pyd > t91_cmin4_build.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> t91_cmin4_build.log
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
"%PYROOT%\python.exe" -c "import os,sys; os.add_dll_directory(r'D:\sn\winports\gap-msvc'); sys.path.insert(0,r'D:\sn\singular-port'); import t91_cmin4; print('import ok'); argv=[b'sage',b'-A',b'-l',b'D:/sn/winports/gap/runtime/opt/gap-4.16.1',b'-m',b'64m',b'-q',b'-E',b'--nointeract',b'-x',b'4096',b'D:/sn/sage-10.10/src/sage/libs/gap/sage.gaprc']; t91_cmin4.run(argv); print('init ok')" > t91_cmin4_run.log 2>&1
echo RUN_RC=%ERRORLEVEL% >> t91_cmin4_run.log
type t91_cmin4_run.log