@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "PYTHONFAULTHANDLER=1"
cd /d D:\sn\sage-10.10
python -X faulthandler -m sage.doctest --serial --warn-long 5.0 src/sage/rings/function_field/place_polymod.py > D:\sn\singular-port\t71_direct1.log 2>&1
echo D1=%ERRORLEVEL% >> D:\sn\singular-port\t71_direct1.log
python -X faulthandler -m sage.doctest --serial --warn-long 5.0 src/sage/rings/function_field/place.py > D:\sn\singular-port\t71_direct2.log 2>&1
echo D2=%ERRORLEVEL% >> D:\sn\singular-port\t71_direct2.log
