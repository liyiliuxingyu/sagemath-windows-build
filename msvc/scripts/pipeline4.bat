@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "INCLUDE=%CONDA_PREFIX%\Library\include;%INCLUDE%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_libpolys.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys_rebuild4.log" 2>&1
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys\libpolys.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libpolys.lib" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_kernel.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\kernel_rebuild4.log" 2>&1
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\kernel\libkernel.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libkernel.lib" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_singular_lib.bat" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\singular_rebuild4.log" 2>&1
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\Singular\libSingular.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libSingular.lib" >nul
ninja -C build/cp312 -j 2 "src/sage/libs/singular/singular.cp312-win_amd64.pyd" "src/sage/libs/singular/function.cp312-win_amd64.pyd" "src/sage/libs/singular/option.cp312-win_amd64.pyd" "src/sage/libs/singular/polynomial.cp312-win_amd64.pyd" "src/sage/libs/singular/ring.cp312-win_amd64.pyd" "src/sage/libs/singular/groebner_strategy.cp312-win_amd64.pyd" "src/sage/rings/polynomial/multi_polynomial_libsingular.cp312-win_amd64.pyd" "src/sage/rings/polynomial/multi_polynomial_ideal_libsingular.cp312-win_amd64.pyd" "src/sage/rings/polynomial/multi_polynomial_ring_base.cp312-win_amd64.pyd" "src/sage/rings/polynomial/polynomial_element.cp312-win_amd64.pyd" "src/sage/rings/polynomial/plural.cp312-win_amd64.pyd" "src/sage/rings/finite_rings/element_ntl_gf2e.cp312-win_amd64.pyd" "src/sage/rings/finite_rings/residue_field_ntl_gf2e.cp312-win_amd64.pyd" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\sage_rebuild4.log" 2>&1
echo DONE=%ERRORLEVEL%
