@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl\ecl.exe" -norc --load "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_compile.lisp" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ecl_compile.log 2>&1
