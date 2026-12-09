@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_invalidparam.py > D:\sn\singular-port\t91_invalidparam_out.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_invalidparam_out.log
type D:\sn\singular-port\t91_invalidparam_out.log