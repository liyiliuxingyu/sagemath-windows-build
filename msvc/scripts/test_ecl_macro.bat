@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\singular-port
del /q ecl_macro_test.fasc ecl_macro_test.fas 2>nul
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\ecl_macro_runner.lisp" > D:\sn\singular-port\test_ecl_macro.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_ecl_macro.log
