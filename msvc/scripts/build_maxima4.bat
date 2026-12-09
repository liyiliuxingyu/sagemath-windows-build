@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\winports\pkgs\maxima\src\maxima-5.49.0\src
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\build_max.lisp" > D:\sn\singular-port\maxima_build4.log 2>&1
echo MAXIMA_BUILD=%ERRORLEVEL% >> D:\sn\singular-port\maxima_build4.log
