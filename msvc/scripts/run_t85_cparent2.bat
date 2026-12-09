@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/rings/polynomial/polynomial_zmod_flint.cp312-win_amd64.pyd" > D:\sn\singular-port\t85_rebuild2.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t85_rebuild2.log
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
python -X faulthandler -u D:\sn\singular-port\t85_test_cparent.py > D:\sn\singular-port\t85_test_cparent2.log 2>&1
echo TEST=%ERRORLEVEL% >> D:\sn\singular-port\t85_test_cparent2.log
