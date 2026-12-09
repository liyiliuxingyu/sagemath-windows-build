@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\check_syms2.lisp" > D:\sn\singular-port\ecl_syms2.log 2>&1
