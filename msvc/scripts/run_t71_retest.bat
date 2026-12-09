@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -m sage.doctest --serial src/sage/rings/function_field/place_polymod.py > "D:\sn\singular-port\t71_retest_src_sage_rings_function_field_place_polymod_py.log" 2>&1
echo RC_src_sage_rings_function_field_place_polymod_py=%ERRORLEVEL% >> "D:\sn\singular-port\t71_retest_src_sage_rings_function_field_place_polymod_py.log"
python -m sage.doctest --serial src/sage/rings/function_field/place.py > "D:\sn\singular-port\t71_retest_src_sage_rings_function_field_place_py.log" 2>&1
echo RC_src_sage_rings_function_field_place_py=%ERRORLEVEL% >> "D:\sn\singular-port\t71_retest_src_sage_rings_function_field_place_py.log"
python -m sage.doctest --serial src/sage/rings/function_field/divisor.py > "D:\sn\singular-port\t71_retest_src_sage_rings_function_field_divisor_py.log" 2>&1
echo RC_src_sage_rings_function_field_divisor_py=%ERRORLEVEL% >> "D:\sn\singular-port\t71_retest_src_sage_rings_function_field_divisor_py.log"
python -m sage.doctest --serial src/sage/rings/function_field/function_field.py > "D:\sn\singular-port\t71_retest_src_sage_rings_function_field_function_field_py.log" 2>&1
echo RC_src_sage_rings_function_field_function_field_py=%ERRORLEVEL% >> "D:\sn\singular-port\t71_retest_src_sage_rings_function_field_function_field_py.log"
python -m sage.doctest --serial src/sage/rings/bernoulli_mod_p.pyx > "D:\sn\singular-port\t71_retest_src_sage_rings_bernoulli_mod_p_pyx.log" 2>&1
echo RC_src_sage_rings_bernoulli_mod_p_pyx=%ERRORLEVEL% >> "D:\sn\singular-port\t71_retest_src_sage_rings_bernoulli_mod_p_pyx.log"
python -m sage.doctest --serial src/sage/rings/fraction_field_element.pyx > "D:\sn\singular-port\t71_retest_src_sage_rings_fraction_field_element_pyx.log" 2>&1
echo RC_src_sage_rings_fraction_field_element_pyx=%ERRORLEVEL% >> "D:\sn\singular-port\t71_retest_src_sage_rings_fraction_field_element_pyx.log"
python -m sage.doctest --serial src/sage/matrix/echelon_matrix.pyx > "D:\sn\singular-port\t71_retest_src_sage_matrix_echelon_matrix_pyx.log" 2>&1
echo RC_src_sage_matrix_echelon_matrix_pyx=%ERRORLEVEL% >> "D:\sn\singular-port\t71_retest_src_sage_matrix_echelon_matrix_pyx.log"
python -m sage.doctest --serial src/sage/rings/finite_rings/element_pari_ffelt.pyx > "D:\sn\singular-port\t71_retest_src_sage_rings_finite_rings_element_pari_ffelt_pyx.log" 2>&1
echo RC_src_sage_rings_finite_rings_element_pari_ffelt_pyx=%ERRORLEVEL% >> "D:\sn\singular-port\t71_retest_src_sage_rings_finite_rings_element_pari_ffelt_pyx.log"
python -m sage.doctest --serial src/sage/rings/finite_rings/finite_field_pari_ffelt.py > "D:\sn\singular-port\t71_retest_src_sage_rings_finite_rings_finite_field_pari_ffelt_py.log" 2>&1
echo RC_src_sage_rings_finite_rings_finite_field_pari_ffelt_py=%ERRORLEVEL% >> "D:\sn\singular-port\t71_retest_src_sage_rings_finite_rings_finite_field_pari_ffelt_py.log"