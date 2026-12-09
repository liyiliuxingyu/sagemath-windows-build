@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "PYTHONFAULTHANDLER=1"
cd /d D:\sn\sage-10.10
python -m sage.doctest --serial src/sage/rings/function_field/place_polymod.py > D:\sn\singular-port\t71_place_polymod.log 2>&1
echo RCPP=%ERRORLEVEL% >> D:\sn\singular-port\t71_place_polymod.log
python -m sage.doctest --serial src/sage/rings/function_field/divisor.py > D:\sn\singular-port\t71_divisor.log 2>&1
echo RCDIV=%ERRORLEVEL% >> D:\sn\singular-port\t71_divisor.log
