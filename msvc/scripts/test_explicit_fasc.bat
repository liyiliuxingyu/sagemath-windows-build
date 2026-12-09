@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\singular-port
del /q hello3.fasc hello3.fas 2>nul
"D:\sn\winports\ecl\ecl.exe" -norc --load "D:\sn\singular-port\test_explicit_fasc.lisp" > D:\sn\singular-port\test_explicit_fasc.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_explicit_fasc.log
dir /b hello3.* >> D:\sn\singular-port\test_explicit_fasc.log 2>&1
