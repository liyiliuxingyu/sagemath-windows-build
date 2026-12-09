@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
del /q D:\sn\singular-port\hello2.fas 2>nul
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\test_hello_compile_load.lisp" > D:\sn\singular-port\test_hello_compile_load.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_hello_compile_load.log
