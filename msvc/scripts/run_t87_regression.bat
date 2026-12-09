@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -m sage.doctest --serial --timeout 900 src/sage/rings/polynomial/multi_polynomial_libsingular.pyx > D:\sn\singular-port\t87_dt_mpoly.log 2>&1
echo MP=%ERRORLEVEL% >> D:\sn\singular-port\t87_dt_mpoly.log
python -m sage.doctest --serial --timeout 600 src/sage/rings/fraction_field.py > D:\sn\singular-port\t87_dt_ff.log 2>&1
echo FF=%ERRORLEVEL% >> D:\sn\singular-port\t87_dt_ff.log
python -m sage.doctest --serial --timeout 600 src/sage/rings/polynomial/multi_polynomial_ideal.py > D:\sn\singular-port\t87_dt_mpi.log 2>&1
echo MPI=%ERRORLEVEL% >> D:\sn\singular-port\t87_dt_mpi.log
