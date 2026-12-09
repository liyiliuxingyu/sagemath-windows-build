@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t86_givaro_test2.py > D:\sn\singular-port\t86_givaro_test2.log 2>&1
echo USE=%ERRORLEVEL% >> D:\sn\singular-port\t86_givaro_test2.log
python -m sage.doctest --serial --timeout 300 src/sage/rings/finite_rings/finite_field_constructor.py > D:\sn\singular-port\t86_dt_constructor.log 2>&1
echo CON=%ERRORLEVEL% >> D:\sn\singular-port\t86_dt_constructor.log
python -m sage.doctest --serial --timeout 300 src/sage/rings/finite_rings/element_pari_ffelt.pyx > D:\sn\singular-port\t86_dt_pari_ffelt.log 2>&1
echo PF=%ERRORLEVEL% >> D:\sn\singular-port\t86_dt_pari_ffelt.log
python -m sage.doctest --serial --timeout 300 src/sage/rings/finite_rings/residue_field.pyx > D:\sn\singular-port\t86_dt_residue_field.log 2>&1
echo RF=%ERRORLEVEL% >> D:\sn\singular-port\t86_dt_residue_field.log
cd /d D:\sn\singular-port
cmd /c run_capability2.bat > D:\sn\singular-port\t86_capability.log 2>&1
echo CAP=%ERRORLEVEL% >> D:\sn\singular-port\t86_capability.log
