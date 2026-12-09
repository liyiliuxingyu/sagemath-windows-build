@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/libs/gap/util.cp312-win_amd64.pyd" > D:\sn\singular-port\t91_rebuild_util.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t91_rebuild_util.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.libs.gap.libgap; print('libgap ok')" > D:\sn\singular-port\t91_milestones.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_milestones.log
type D:\sn\singular-port\t91_milestones.log | findstr /C:"LIBGAP-INIT" /C:"RC="