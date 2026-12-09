@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -m mesonbuild.mesonmain setup --reconfigure build/cp312 > D:\sn\singular-port\t91_shim_reconfig.log 2>&1
echo RECONF=%ERRORLEVEL% >> D:\sn\singular-port\t91_shim_reconfig.log
ninja -C build/cp312 "src/sage/libs/gap/util.cp312-win_amd64.pyd" > D:\sn\singular-port\t91_shim_build2.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t91_shim_build2.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
echo attempt 1
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
echo RC1=%ERRORLEVEL%
echo attempt 2
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('libgap ok', g.libgap.eval('1+1'))"
echo RC2=%ERRORLEVEL%