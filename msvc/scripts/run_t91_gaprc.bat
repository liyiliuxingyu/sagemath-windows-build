@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
set "GR=D:\sn\sage-10.10\src\sage\libs\gap\sage.gaprc"
if exist "%GR%" ren "%GR%" sage.gaprc.off
echo === import libgap without sage.gaprc ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
echo RC=%ERRORLEVEL%
if exist "%GR%.off" ren "%GR%.off" sage.gaprc
echo restored