@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "E=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
copy /Y "%E%\python.exe" "%E%\python_bigstack.exe" >nul
editbin /STACK:33554432 "%E%\python_bigstack.exe" > D:\sn\singular-port\t91_editbin.log 2>&1
echo EDITBIN_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_editbin.log
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === bigstack python libgap imports x3 ===
for /L %%i in (1,1,3) do (
  "%E%\python_bigstack.exe" -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
  call echo RC=%%ERRORLEVEL%%
)
echo === bigstack python sage.all x2 ===
for /L %%i in (1,1,2) do (
  "%E%\python_bigstack.exe" -c "from sage.all import *; print('sage.all ok')"
  call echo RC=%%ERRORLEVEL%%
)