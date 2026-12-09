@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\singular-port
del /q ecl_hello.fas 2>nul
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\test_default_compile_load.lisp" > D:\sn\singular-port\test_default_compile_load.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_default_compile_load.log
dir /b ecl_hello.* >> D:\sn\singular-port\test_default_compile_load.log 2>&1
