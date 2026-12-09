@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -m sage.doctest --serial --verbose --timeout 300 src/sage/rings/complex_double.pyx > D:\sn\singular-port\t73_verbose_cd.log 2>&1
echo CD=%ERRORLEVEL% >> D:\sn\singular-port\t73_verbose_cd.log
python -X faulthandler -m sage.doctest --serial --verbose --timeout 300 src/sage/rings/function_field/drinfeld_modules/drinfeld_module.py > D:\sn\singular-port\t73_verbose_dm.log 2>&1
echo DM=%ERRORLEVEL% >> D:\sn\singular-port\t73_verbose_dm.log
