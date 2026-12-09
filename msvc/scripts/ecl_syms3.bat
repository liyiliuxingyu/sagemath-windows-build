@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\check_syms3.lisp" > D:\sn\singular-port\ecl_syms3.log 2>&1
