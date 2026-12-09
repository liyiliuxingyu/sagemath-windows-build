@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
set "SAGE_GAP_NO_BOOTSTRAP=1"
cd /d D:\sn\sage-10.10
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_e1.py > D:\sn\singular-port\t91_e1.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_e1.log
type D:\sn\singular-port\t91_e1.log