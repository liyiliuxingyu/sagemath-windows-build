@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1
set "LDFLAGS="
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "INCLUDE=%CONDA_PREFIX%\Library\include;%INCLUDE%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
ninja -C build/cp312 -j2 src/sage/libs/gap/element.cp312-win_amd64.pyd src/sage/libs/gap/libgap.cp312-win_amd64.pyd src/sage/libs/gap/util.cp312-win_amd64.pyd src/sage/groups/libgap_wrapper.cp312-win_amd64.pyd src/sage/matrix/matrix_gap.cp312-win_amd64.pyd src/sage/coding/codecan/autgroup_can_label.cp312-win_amd64.pyd src/sage/coding/codecan/codecan.cp312-win_amd64.pyd src/sage/combinat/enumeration_mod_permgroup.cp312-win_amd64.pyd src/sage/combinat/root_system/reflection_group_c.cp312-win_amd64.pyd src/sage/combinat/root_system/reflection_group_element.cp312-win_amd64.pyd src/sage/geometry/palp_normal_form.cp312-win_amd64.pyd src/sage/groups/matrix_gps/group_element_gap.cp312-win_amd64.pyd > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_gap_pyd3.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_gap_pyd3.log
