@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
set "MAXIMA_LAYOUT_AUTOTOOLS=false"
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\test_require_maxima.lisp" > D:\sn\singular-port\test_require_maxima.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_require_maxima.log
