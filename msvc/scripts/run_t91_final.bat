@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/libs/gap/util.cp312-win_amd64.pyd" > D:\sn\singular-port\t91_final_build.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t91_final_build.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print('sage.all ok', factor(123456))"
echo ALL_RC=%ERRORLEVEL%
call "D:\sn\singular-port\run_ci.bat" > D:\sn\singular-port\t91_final_ci.log 2>&1
echo CI_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_final_ci.log
type D:\sn\singular-port\t91_final_ci.log | findstr /C:"CI:" /C:"CI_RC"