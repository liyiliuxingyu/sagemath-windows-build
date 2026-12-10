@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl\ecl.exe" -norc --load "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ds_test.lisp" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ds_test.log 2>&1
echo DS_EXIT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ds_test.log
