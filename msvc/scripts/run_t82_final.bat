@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
set "SAGE_ENABLE_GF2E_DENSE=1"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t82_m4rie_final_test.py > D:\sn\singular-port\t82_m4rie_final.log 2>&1
echo MF=%ERRORLEVEL% >> D:\sn\singular-port\t82_m4rie_final.log
