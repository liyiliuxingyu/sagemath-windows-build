@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/libs/gap/util.cp312-win_amd64.pyd" > D:\sn\singular-port\t91_boot_build2.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t91_boot_build2.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.libs.gap.util as u; print('import ok'); u.debug_via_python()"
echo RC=%ERRORLEVEL%