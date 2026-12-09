@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
"D:\sn\winports\ecl\ecl.exe" -norc --eval "(print (+ 1 2))" --eval "(quit)" > D:\sn\singular-port\ecl_test.log 2>&1
echo ECL_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\ecl_test.log
