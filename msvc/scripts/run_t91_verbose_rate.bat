@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === verbose sage.all x3 ===
for /L %%i in (1,1,3) do (
  "%CONDA_PREFIX%\python.exe" -v -c "import sage.all; print('sage.all ok')" 2>nul
  call echo RC=%%ERRORLEVEL%%
)
echo === verbose libgap x3 ===
for /L %%i in (1,1,3) do (
  "%CONDA_PREFIX%\python.exe" -v -c "import sage.libs.gap.libgap; print('libgap ok')" 2>nul
  call echo RC=%%ERRORLEVEL%%
)