@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t88_zmod50.py > D:\sn\singular-port\t88_zmod50.log 2>&1
echo T=%ERRORLEVEL% >> D:\sn\singular-port\t88_zmod50.log
python -m sage.doctest --serial --timeout 300 src/sage/rings/finite_rings/integer_mod_ring.py > D:\sn\singular-port\t88_dt_imr3.log 2>&1
echo IMR=%ERRORLEVEL% >> D:\sn\singular-port\t88_dt_imr3.log
