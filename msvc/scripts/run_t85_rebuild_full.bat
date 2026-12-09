@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
ninja -C build/cp312 > D:\sn\singular-port\t85_rebuild_full.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t85_rebuild_full.log
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
python -u D:\sn\singular-port\t85_test2.py > D:\sn\singular-port\t85_test2b.log 2>&1
echo T2B=%ERRORLEVEL% >> D:\sn\singular-port\t85_test2b.log
