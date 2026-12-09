@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === PYTHONMALLOC=debug import sage.all ===
set "PYTHONMALLOC=debug"
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.all; print('sage.all ok')"
echo DEBUG_RC=%ERRORLEVEL%
set "PYTHONMALLOC="
echo === PYTHONDEVMODE=1 import sage.all ===
set "PYTHONDEVMODE=1"
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.all; print('sage.all ok')"
echo DEV_RC=%ERRORLEVEL%
set "PYTHONDEVMODE="
echo === plain x3 ===
for /L %%i in (1,1,3) do (
  "%CONDA_PREFIX%\python.exe" -c "import sage.all; print('sage.all ok')"
  call echo RC=%%ERRORLEVEL%%
)
