@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -m sage.doctest --serial --verbose --timeout 300 src/sage/rings/finite_rings/element_base.pyx > D:\sn\singular-port\t88_verbose_eb2.log 2>&1
echo EB=%ERRORLEVEL% >> D:\sn\singular-port\t88_verbose_eb2.log
python -X faulthandler -m sage.doctest --serial --verbose --timeout 300 src/sage/rings/finite_rings/finite_field_base.pyx > D:\sn\singular-port\t88_verbose_ffb.log 2>&1
echo FFB=%ERRORLEVEL% >> D:\sn\singular-port\t88_verbose_ffb.log
python -X faulthandler -m sage.doctest --serial --verbose --timeout 300 src/sage/rings/finite_rings/integer_mod_ring.py > D:\sn\singular-port\t88_verbose_imr2.log 2>&1
echo IMR=%ERRORLEVEL% >> D:\sn\singular-port\t88_verbose_imr2.log
