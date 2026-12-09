@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === element x5 ===
for /L %%i in (1,1,5) do (
  "%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.element; print('element ok')"
  call echo RC=%%ERRORLEVEL%%
)
echo === util x5 ===
for /L %%i in (1,1,5) do (
  "%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.util; print('util ok')"
  call echo RC=%%ERRORLEVEL%%
)
echo === libgap x5 ===
for /L %%i in (1,1,5) do (
  "%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
  call echo RC=%%ERRORLEVEL%%
)
echo === libgap verbose x2 ===
for /L %%i in (1,1,2) do (
  "%CONDA_PREFIX%\python.exe" -v -c "import sage.libs.gap.libgap; print('libgap ok')" >nul 2>&1
  call echo RC=%%ERRORLEVEL%%
)
