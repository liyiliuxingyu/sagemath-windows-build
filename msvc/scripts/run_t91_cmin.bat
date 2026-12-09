@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PYROOT=%CONDA_PREFIX%"
set "GAPLIBS=D:\sn\winports\gap-msvc"
cd /d D:\sn\singular-port
"%PYROOT%\Scripts\cython.exe" t91_cmin.pyx -o t91_cmin.c > t91_cmin_cython.log 2>&1
echo CYTHON_RC=%ERRORLEVEL% >> t91_cmin_cython.log
cl /nologo /LD /MD /O2 /w /I "%PYROOT%\include" /I "D:\sn\singular-port" t91_cmin.c /link /LIBPATH:"%GAPLIBS%" libgap.lib /LIBPATH:"%PYROOT%\libs" python312.lib /OUT:t91_cmin.pyd > t91_cmin_build.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> t91_cmin_build.log
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
"%PYROOT%\python.exe" -c "import os,sys; os.add_dll_directory(r'D:\sn\winports\gap-msvc'); sys.path.insert(0,r'D:\sn\singular-port'); import t91_cmin; print('import ok'); t91_cmin.run(); print('init ok')" > t91_cmin_run.log 2>&1
echo RUN_RC=%ERRORLEVEL% >> t91_cmin_run.log
type t91_cmin_run.log