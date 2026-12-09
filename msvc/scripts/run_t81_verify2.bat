@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -m sage.doctest --serial --timeout 300 src/sage/misc/package_dir.py > D:\sn\singular-port\t81_verify2_package_dir_py.log 2>&1
echo RC_package_dir_py=%ERRORLEVEL% >> D:\sn\singular-port\t81_verify2_package_dir_py.log
python -m sage.doctest --serial --timeout 300 src/sage/misc/sageinspect.py > D:\sn\singular-port\t81_verify2_sageinspect_py.log 2>&1
echo RC_sageinspect_py=%ERRORLEVEL% >> D:\sn\singular-port\t81_verify2_sageinspect_py.log
python -m sage.doctest --serial --timeout 300 src/sage/structure/sage_object.pyx > D:\sn\singular-port\t81_verify2_sage_object_pyx.log 2>&1
echo RC_sage_object_pyx=%ERRORLEVEL% >> D:\sn\singular-port\t81_verify2_sage_object_pyx.log
python -m sage.doctest --serial --timeout 300 src/sage/misc/randstate.pyx > D:\sn\singular-port\t81_verify2_randstate_pyx.log 2>&1
echo RC_randstate_pyx=%ERRORLEVEL% >> D:\sn\singular-port\t81_verify2_randstate_pyx.log