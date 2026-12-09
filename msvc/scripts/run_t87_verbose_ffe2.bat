@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -m sage.doctest --serial --verbose --timeout 300 src/sage/rings/fraction_field_element.pyx > D:\sn\singular-port\t87_verbose_ffe2.log 2>&1
echo F=%ERRORLEVEL% >> D:\sn\singular-port\t87_verbose_ffe2.log
