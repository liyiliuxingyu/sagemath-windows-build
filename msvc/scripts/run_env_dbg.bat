@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\winports\gap-msvc
gap.exe -A -q -b -E -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" "D:/sn/singular-port/env_dbg.g" > D:\sn\singular-port\env_dbg.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\env_dbg.log
echo === exec file === >> D:\sn\singular-port\env_dbg.log
type D:\sn\singular-port\exec_dbg2.txt >> D:\sn\singular-port\env_dbg.log 2>&1
