@echo off
setlocal EnableDelayedExpansion
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d C:\
for /L %%i in (1,1,4) do (
  "%CONDA_PREFIX%\python.exe" -c "exec(open(r'D:\sn\singular-port\t90_wrap_min.py').read())"
  echo WRAP%%i=!ERRORLEVEL!
)
for /L %%i in (1,1,4) do (
  "%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
  echo PATCH%%i=!ERRORLEVEL!
)
