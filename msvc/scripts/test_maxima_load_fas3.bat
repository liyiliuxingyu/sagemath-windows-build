@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\test_maxima_load_fas3.lisp" > D:\sn\singular-port\maxima_load_fas3.log 2>&1
echo LOAD_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\maxima_load_fas3.log
