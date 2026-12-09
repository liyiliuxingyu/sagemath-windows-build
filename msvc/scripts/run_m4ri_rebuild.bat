@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
ninja -C build/cp312 > D:\sn\singular-port\m4ri_rebuild.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\m4ri_rebuild.log
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
python -X faulthandler -u D:\sn\singular-port\t71_m4ri.py > D:\sn\singular-port\t71_m4ri2.log 2>&1
echo TEST=%ERRORLEVEL% >> D:\sn\singular-port\t71_m4ri2.log
