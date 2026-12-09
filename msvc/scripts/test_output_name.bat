@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
del /q D:\sn\singular-port\out_test.fas D:\sn\singular-port\out_test.fasc 2>nul
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\test_output_name.lisp" > D:\sn\singular-port\test_output_name.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_output_name.log
dir /b D:\sn\singular-port\out_test.* >> D:\sn\singular-port\test_output_name.log 2>&1
