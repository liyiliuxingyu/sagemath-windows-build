@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PYROOT=%CONDA_PREFIX%"
cd /d D:\sn\singular-port
cl /nologo /LD /MD /O2 /w /FI"D:\sn\singular-port\gap_msvc_compat.h" /I "D:\sn\winports\gap\include" /I "D:\sn\winports\gap\include\gap" /I "D:\sn\winports\gap-msvc\build" /I "%PYROOT%\include" t91_modh.c /link /LIBPATH:"D:\sn\winports\gap-msvc" libgap.lib /LIBPATH:"%PYROOT%\libs" python312.lib /OUT:t91_modh.pyd > t91_modh_build.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> t91_modh_build.log
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
"%PYROOT%\python.exe" -c "import os,sys; os.add_dll_directory(r'D:\sn\winports\gap-msvc'); sys.path.insert(0,r'D:\sn\singular-port'); import t91_modh; print('import ok'); t91_modh.run_gap(); print('init ok')" > t91_modh_run.log 2>&1
echo RUN_RC=%ERRORLEVEL% >> t91_modh_run.log
type t91_modh_run.log