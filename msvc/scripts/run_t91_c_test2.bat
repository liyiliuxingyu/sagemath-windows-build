@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\sn\singular-port
cl /nologo /LD /MD /O2 /w t91_test_gapinit.c /link /LIBPATH:"D:\sn\winports\gap-msvc" libgap.lib /OUT:t91_test_gapinit.dll > t91_test_gapinit_build.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> t91_test_gapinit_build.log
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
"%CONDA_PREFIX%\python.exe" -c "import ctypes; d=ctypes.WinDLL(r'D:\sn\singular-port\t91_test_gapinit.dll'); print('init:', d.run_gap()); print('eval:', d.eval_gap())" > t91_test_gapinit_run.log 2>&1
echo RUN_RC=%ERRORLEVEL% >> t91_test_gapinit_run.log
type t91_test_gapinit_run.log