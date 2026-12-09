@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/rings/polynomial/multi_polynomial_libsingular.cp312-win_amd64.pyd" > D:\sn\singular-port\t87_rebuild_mpoly.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t87_rebuild_mpoly.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
python -X faulthandler -u D:\sn\singular-port\t87_gcd1.py > D:\sn\singular-port\t87_gcd1b.log 2>&1
echo G1=%ERRORLEVEL% >> D:\sn\singular-port\t87_gcd1b.log
python -X faulthandler -u D:\sn\singular-port\t87_frac1.py > D:\sn\singular-port\t87_frac1b.log 2>&1
echo F1=%ERRORLEVEL% >> D:\sn\singular-port\t87_frac1b.log
python -X faulthandler -u D:\sn\singular-port\t87_div_div1.py > D:\sn\singular-port\t87_div1b.log 2>&1
echo D1=%ERRORLEVEL% >> D:\sn\singular-port\t87_div1b.log
python -m sage.doctest --serial --timeout 300 src/sage/rings/fraction_field_element.pyx > D:\sn\singular-port\t87_dt_ffe.log 2>&1
echo FFE=%ERRORLEVEL% >> D:\sn\singular-port\t87_dt_ffe.log
