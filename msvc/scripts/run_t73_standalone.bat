@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t73_cd_test.py > D:\sn\singular-port\t73_cd_test.log 2>&1
echo CD=%ERRORLEVEL% >> D:\sn\singular-port\t73_cd_test.log
python -X faulthandler -u D:\sn\singular-port\t73_dm_test.py > D:\sn\singular-port\t73_dm_test.log 2>&1
echo DM=%ERRORLEVEL% >> D:\sn\singular-port\t73_dm_test.log
