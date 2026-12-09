@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\sn\singular-port
cl /nologo /LD /MD /O2 /w t91_cb.c /link /OUT:t91_cb.dll > t91_cb_build.log 2>&1
echo CB_BUILD=%ERRORLEVEL% >> t91_cb_build.log
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_smoke2.py > D:\sn\singular-port\t91_smoke2.log 2>&1
echo SMOKE2_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_smoke2.log
type D:\sn\singular-port\t91_smoke2.log