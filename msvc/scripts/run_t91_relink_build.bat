@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
set "G=build\cp312\src\sage\libs\gap"
del /Q "%G%\element.cp312-win_amd64.pyd" "%G%\libgap.cp312-win_amd64.pyd" "%G%\util.cp312-win_amd64.pyd"
ninja -C build/cp312 "src/sage/libs/gap/element.cp312-win_amd64.pyd" "src/sage/libs/gap/libgap.cp312-win_amd64.pyd" "src/sage/libs/gap/util.cp312-win_amd64.pyd" > D:\sn\singular-port\t91_relink_gap.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t91_relink_gap.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
echo relinked build done