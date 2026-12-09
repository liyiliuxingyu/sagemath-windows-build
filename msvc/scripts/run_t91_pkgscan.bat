@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
set "P=D:\sn\winports\gap\runtime\opt\gap-4.16.1\pkg"
if exist "%P%\orb\PackageInfo.g" ren "%P%\orb\PackageInfo.g" PackageInfo.g.off
if exist "%P%\orb\init.g" ren "%P%\orb\init.g" init.g.off
if exist "%P%\gauss\PackageInfo.g" ren "%P%\gauss\PackageInfo.g" PackageInfo.g.off
echo === import libgap without orb/gauss package metadata ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('libgap ok')"
echo RC=%ERRORLEVEL%
if exist "%P%\orb\PackageInfo.g.off" ren "%P%\orb\PackageInfo.g.off" PackageInfo.g
if exist "%P%\orb\init.g.off" ren "%P%\orb\init.g.off" init.g
if exist "%P%\gauss\PackageInfo.g.off" ren "%P%\gauss\PackageInfo.g.off" PackageInfo.g
echo restored