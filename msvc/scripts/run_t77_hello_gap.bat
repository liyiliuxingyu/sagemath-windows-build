@echo off
set "GAP=D:\sn\winports\gap-msvc\gap.exe"
set "ROOT=D:\sn\winports\gap\runtime\opt\gap-4.16.1"
"%GAP%" -A -q -l "%ROOT%" < D:\sn\singular-port\t77_hello_gap.g > D:\sn\singular-port\t77_hello_gap.log 2>&1
echo HELLORC=%ERRORLEVEL% >> D:\sn\singular-port\t77_hello_gap.log
