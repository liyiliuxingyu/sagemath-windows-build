@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\check_maxima_system.lisp" > D:\sn\singular-port\check_maxima_system.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\check_maxima_system.log
