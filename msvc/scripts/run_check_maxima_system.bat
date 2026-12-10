@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl\ecl.exe" -norc --load "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_maxima_system.lisp" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_maxima_system.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_maxima_system.log
