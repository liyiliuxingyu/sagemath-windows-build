@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/rings/finite_rings/element_base.pyx src/sage/rings/finite_rings/finite_field_base.pyx src/sage/rings/finite_rings/integer_mod_ring.py src/sage/rings/function_field/drinfeld_modules/action.py src/sage/rings/function_field/drinfeld_modules/anderson_motive.py src/sage/rings/function_field/drinfeld_modules/carlitz_module.py src/sage/rings/function_field/drinfeld_modules/homset.py src/sage/rings/function_field/drinfeld_modules/morphism.py src/sage/rings/function_field/element.pyx src/sage/rings/function_field/extensions.py --timeout 300 --tag t88 --rerun-failed >> D:\sn\singular-port\t88_regression.log 2>&1
echo REG=%ERRORLEVEL% >> D:\sn\singular-port\t88_regression.log
