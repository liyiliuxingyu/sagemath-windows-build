@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t86_givaro_test.py > D:\sn\singular-port\t86_givaro_test.log 2>&1
echo IMPORT=%ERRORLEVEL% >> D:\sn\singular-port\t86_givaro_test.log
python -m sage.doctest --serial --timeout 300 src/sage/rings/finite_rings/element_givaro.pyx > D:\sn\singular-port\t86_dt_element_givaro.log 2>&1
echo EG=%ERRORLEVEL% >> D:\sn\singular-port\t86_dt_element_givaro.log
python -m sage.doctest --serial --timeout 300 src/sage/rings/finite_rings/finite_field_givaro.py > D:\sn\singular-port\t86_dt_finite_field_givaro.log 2>&1
echo FFG=%ERRORLEVEL% >> D:\sn\singular-port\t86_dt_finite_field_givaro.log
python -m sage.doctest --serial --timeout 300 src/sage/rings/finite_rings/hom_finite_field_givaro.pyx > D:\sn\singular-port\t86_dt_hom_givaro.log 2>&1
echo HOM=%ERRORLEVEL% >> D:\sn\singular-port\t86_dt_hom_givaro.log
python -m sage.doctest --serial --timeout 300 src/sage/rings/finite_rings/residue_field_givaro.pyx > D:\sn\singular-port\t86_dt_residue_givaro.log 2>&1
echo RES=%ERRORLEVEL% >> D:\sn\singular-port\t86_dt_residue_givaro.log
