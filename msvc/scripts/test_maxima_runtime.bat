@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
set "MAXIMA_PREFIX=D:\sn\winports\pkgs\maxima\src\maxima-5.49.0"
set "MAXIMA_USERDIR=D:\sn\winports\maxima\userdir"
set "MAXIMA_LAYOUT_AUTOTOOLS=false"
if not exist "%MAXIMA_USERDIR%" mkdir "%MAXIMA_USERDIR%"
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\test_maxima_runtime.lisp" > D:\sn\singular-port\test_maxima_runtime.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_maxima_runtime.log
