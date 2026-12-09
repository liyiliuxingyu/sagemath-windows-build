@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "B=D:\sn\sage-10.10\build\cp312\src\sage"
del /q "%B%\rings\fraction_field_FpT.cp312-win_amd64.pyd" 2>nul
del /q "%B%\rings\fraction_field_FpT.cp312-win_amd64.pyd.p\*.obj" 2>nul
del /q "%B%\rings\fraction_field_FpT.cp312-win_amd64.pyd.p\*.pyx.cpp" 2>nul
del /q "%B%\matrix\matrix_modn_dense_flint.cp312-win_amd64.pyd" 2>nul
del /q "%B%\matrix\matrix_modn_dense_flint.cp312-win_amd64.pyd.p\*.obj" 2>nul
del /q "%B%\matrix\matrix_modn_dense_flint.cp312-win_amd64.pyd.p\*.pyx.cpp" 2>nul
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/rings/fraction_field_FpT.cp312-win_amd64.pyd" "src/sage/matrix/matrix_modn_dense_flint.cp312-win_amd64.pyd" > D:\sn\singular-port\t85_rebuild5.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t85_rebuild5.log
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
python -u D:\sn\singular-port\t85_test2.py > D:\sn\singular-port\t85_test2c.log 2>&1
echo T2C=%ERRORLEVEL% >> D:\sn\singular-port\t85_test2c.log
