@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/rings/polynomial/polynomial_zmod_flint.cp312-win_amd64.pyd" > D:\sn\singular-port\t88_rebuild_zmod2.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t88_rebuild_zmod2.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
python -X faulthandler -u D:\sn\singular-port\t88_fix_test.py > D:\sn\singular-port\t88_fix_test2.log 2>&1
echo TEST=%ERRORLEVEL% >> D:\sn\singular-port\t88_fix_test2.log
