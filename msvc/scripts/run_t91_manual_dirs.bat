@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
for /L %%i in (1,1,3) do (
  "%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_manual_dirs.py
  call echo RC=%%ERRORLEVEL%%
)
