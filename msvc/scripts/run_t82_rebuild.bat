@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "B=D:\sn\sage-10.10\build\cp312\src\sage\matrix\matrix_gf2e_dense.cp312-win_amd64.pyd"
del /q "%B%" 2>nul
rmdir /S /Q "%B%.p" 2>nul
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/matrix/matrix_gf2e_dense.cp312-win_amd64.pyd" > D:\sn\singular-port\t82_rebuild.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t82_rebuild.log
