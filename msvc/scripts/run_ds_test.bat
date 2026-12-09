@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\ds_test.lisp" > D:\sn\singular-port\ds_test.log 2>&1
echo DS_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\ds_test.log
