@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PYROOT=%CONDA_PREFIX%"
cd /d D:\sn\singular-port
cl /nologo /LD /MD /O2 /w /I "%PYROOT%\include" t91_mod.c /link /LIBPATH:"D:\sn\winports\gap-msvc" libgap.lib /LIBPATH:"%PYROOT%\libs" python312.lib /OUT:t91_mod.pyd > t91_mod_build.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> t91_mod_build.log
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
"%PYROOT%\python.exe" -c "import sys; sys.path.insert(0, r'D:\sn\singular-port'); import t91_mod; print('import ok'); t91_mod.run_gap(); print('init ok')" > D:\sn\singular-port\t91_mod_run.log 2>&1
echo RUN_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_mod_run.log
type D:\sn\singular-port\t91_mod_run.log