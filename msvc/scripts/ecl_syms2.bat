@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl\ecl.exe" -norc --load "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_syms2.lisp" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ecl_syms2.log 2>&1
