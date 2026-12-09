@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -m sage.doctest --serial src/sage/rings/polynomial/polynomial_zmod_flint.pyx > D:\sn\singular-port\t85_dt_zmod.log 2>&1
echo ZMOD=%ERRORLEVEL% >> D:\sn\singular-port\t85_dt_zmod.log
python -m sage.doctest --serial src/sage/rings/fraction_field_FpT.pyx > D:\sn\singular-port\t85_dt_fpt.log 2>&1
echo FPT=%ERRORLEVEL% >> D:\sn\singular-port\t85_dt_fpt.log
python -m sage.doctest --serial src/sage/matrix/matrix_modn_dense_flint.pyx > D:\sn\singular-port\t85_dt_modn.log 2>&1
echo MODN=%ERRORLEVEL% >> D:\sn\singular-port\t85_dt_modn.log
