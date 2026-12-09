@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "B=D:\sn\sage-10.10\build\cp312\src\sage"
del /q "%B%\rings\polynomial\polynomial_zmod_flint.cp312-win_amd64.pyd" 2>nul
del /q "%B%\rings\polynomial\polynomial_zmod_flint.cp312-win_amd64.pyd.p\*.obj" 2>nul
del /q "%B%\rings\polynomial\polynomial_zmod_flint.cp312-win_amd64.pyd.p\*.pyx.cpp" 2>nul
del /q "%B%\rings\fraction_field_FpT.cp312-win_amd64.pyd" 2>nul
del /q "%B%\rings\fraction_field_FpT.cp312-win_amd64.pyd.p\*.obj" 2>nul
del /q "%B%\rings\fraction_field_FpT.cp312-win_amd64.pyd.p\*.pyx.cpp" 2>nul
del /q "%B%\matrix\matrix_modn_dense_flint.cp312-win_amd64.pyd" 2>nul
del /q "%B%\matrix\matrix_modn_dense_flint.cp312-win_amd64.pyd.p\*.obj" 2>nul
del /q "%B%\matrix\matrix_modn_dense_flint.cp312-win_amd64.pyd.p\*.pyx.cpp" 2>nul
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/rings/polynomial/polynomial_zmod_flint.cp312-win_amd64.pyd" "src/sage/rings/fraction_field_FpT.cp312-win_amd64.pyd" "src/sage/matrix/matrix_modn_dense_flint.cp312-win_amd64.pyd" > D:\sn\singular-port\t85_revert_rebuild.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t85_revert_rebuild.log
