@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/libs/gap/util.cp312-win_amd64.pyd" >nul 2>&1
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
set "SAGE_GAP_NO_BOOTSTRAP=1"
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_e3.py > D:\sn\singular-port\t91_e3.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_e3.log
type D:\sn\singular-port\t91_e3.log