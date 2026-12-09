@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\smoke_both_instr.py > D:\sn\singular-port\t91_both_instr.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_both_instr.log
type D:\sn\singular-port\t91_both_instr.log