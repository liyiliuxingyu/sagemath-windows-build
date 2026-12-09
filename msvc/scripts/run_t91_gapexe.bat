@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap\runtime\bin;D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\winports\gap-msvc
echo === gap-msvc gap.exe basic ===
gap.exe -A -l "D:\sn\winports\gap\runtime\opt\gap-4.16.1" -q -b -c "Print(1+1,"\n"); QUIT;" > D:\sn\singular-port\t91_gapexe.log 2>&1
echo GAP_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_gapexe.log
type D:\sn\singular-port\t91_gapexe.log