@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -m mesonbuild.mesonmain setup --reconfigure build/cp312 > D:\sn\singular-port\t86_reconfig2.log 2>&1
echo RECONF=%ERRORLEVEL% >> D:\sn\singular-port\t86_reconfig2.log
ninja -C build/cp312 "src/sage/rings/finite_rings/element_givaro.cp312-win_amd64.pyd" "src/sage/rings/finite_rings/hom_finite_field_givaro.cp312-win_amd64.pyd" > D:\sn\singular-port\t86_build2.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t86_build2.log
