@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\winports\gap-msvc
gap.exe -A -q -b -E -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" "D:/sn/singular-port/exec_dbg2.g" > D:\sn\singular-port\exec_dbg2_out.log 2>&1
echo GAP_SCRIPT_RC=%ERRORLEVEL% >> D:\sn\singular-port\exec_dbg2_out.log
echo === OUTPUT FILE === >> D:\sn\singular-port\exec_dbg2_out.log
type D:\sn\singular-port\exec_dbg2.txt >> D:\sn\singular-port\exec_dbg2_out.log 2>&1
