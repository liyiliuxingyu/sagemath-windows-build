@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\sn\singular-port
link /nologo /LD /OUT:t91_test_gapinit2.dll t91_test_gapinit.obj /LIBPATH:"D:\sn\winports\gap-msvc" libgap.lib > t91_c2_build.log 2>&1
echo LINK_RC=%ERRORLEVEL% >> t91_c2_build.log
call "D:\sn\singular-port\env_sage_dev.bat" >nul
py -c "print(1)" >nul 2>&1
"%CONDA_PREFIX%\python.exe" -c "import ctypes, os; os.add_dll_directory(r'D:\sn\winports\gap-msvc'); d=ctypes.WinDLL(r'D:\sn\singular-port\t91_test_gapinit2.dll'); print('init:', d.run_gap()); print('eval:', d.eval_gap())" > t91_c2_run.log 2>&1
echo RUN_RC=%ERRORLEVEL% >> t91_c2_run.log
type t91_c2_run.log