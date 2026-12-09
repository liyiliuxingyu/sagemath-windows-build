@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/matrix/matrix_cyclo_dense.pyx src/sage/rings/asymptotic/asymptotics_multivariate_generating_functions.py src/sage/rings/finite_rings/integer_mod.pyx src/sage/rings/fraction_field.py src/sage/rings/function_field/function_field.py src/sage/rings/function_field/jacobian_hess.py src/sage/rings/function_field/jacobian_khuri_makdisi.py --timeout 900 --tag t74 --rerun-failed >> D:\sn\singular-port\t74_timeout_triage.log 2>&1
echo T74_RC=%ERRORLEVEL% >> D:\sn\singular-port\t74_timeout_triage.log
