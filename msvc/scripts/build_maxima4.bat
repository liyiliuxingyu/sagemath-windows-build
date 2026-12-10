@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src
"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl\ecl.exe" -norc --load "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_max.lisp" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\maxima_build4.log 2>&1
echo MAXIMA_BUILD=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\maxima_build4.log
