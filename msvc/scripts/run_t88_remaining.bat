@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t88b_eb2.py > D:\sn\singular-port\t88b_eb2.log 2>&1
echo EB=%ERRORLEVEL% >> D:\sn\singular-port\t88b_eb2.log
python -m sage.doctest --serial --timeout 300 src/sage/rings/finite_rings/element_base.pyx > D:\sn\singular-port\t88_dt_eb.log 2>&1
echo EB_DT=%ERRORLEVEL% >> D:\sn\singular-port\t88_dt_eb.log
python -m sage.doctest --serial --timeout 300 src/sage/rings/finite_rings/finite_field_base.pyx > D:\sn\singular-port\t88_dt_ffb.log 2>&1
echo FFB_DT=%ERRORLEVEL% >> D:\sn\singular-port\t88_dt_ffb.log
python -m sage.doctest --serial --timeout 300 src/sage/rings/finite_rings/integer_mod_ring.py > D:\sn\singular-port\t88_dt_imr.log 2>&1
echo IMR_DT=%ERRORLEVEL% >> D:\sn\singular-port\t88_dt_imr.log
