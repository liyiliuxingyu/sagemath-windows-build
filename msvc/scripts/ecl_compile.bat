@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\test_compile.lisp" > D:\sn\singular-port\ecl_compile.log 2>&1
