@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
sage -t --serial src/sage/rings/finite_rings/integer_mod_ring.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_src_sage_rings_finite_rings_integer_mod_ring_py.log 2>&1
echo RESULT_src_sage_rings_finite_rings_integer_mod_ring_py=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_src_sage_rings_finite_rings_integer_mod_ring_py.log
sage -t --serial src/sage/matrix/matrix_space.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_src_sage_matrix_matrix_space_py.log 2>&1
echo RESULT_src_sage_matrix_matrix_space_py=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_src_sage_matrix_matrix_space_py.log
sage -t --serial src/sage/matrix/matrix0.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_src_sage_matrix_matrix0_pyx.log 2>&1
echo RESULT_src_sage_matrix_matrix0_pyx=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_src_sage_matrix_matrix0_pyx.log
sage -t --serial src/sage/structure/element.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_src_sage_structure_element_pyx.log 2>&1
echo RESULT_src_sage_structure_element_pyx=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_src_sage_structure_element_pyx.log
sage -t --serial src/sage/structure/parent.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_src_sage_structure_parent_pyx.log 2>&1
echo RESULT_src_sage_structure_parent_pyx=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_src_sage_structure_parent_pyx.log
