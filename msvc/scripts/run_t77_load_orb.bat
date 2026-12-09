@echo off
set "GAP=D:\sn\winports\gap-msvc\gap.exe"
set "ROOT=D:\sn\winports\gap\runtime\opt\gap-4.16.1"
"%GAP%" -q -l "%ROOT%" < D:\sn\singular-port\t77_load_orb.g > D:\sn\singular-port\t77_load_orb.log 2>&1
echo LOADRC=%ERRORLEVEL% >> D:\sn\singular-port\t77_load_orb.log
