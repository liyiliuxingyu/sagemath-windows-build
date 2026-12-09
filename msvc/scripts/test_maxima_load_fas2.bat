@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\winports\pkgs\maxima\src\maxima-5.49.0
"D:\sn\winports\ecl\ecl.exe" -norc --eval "(load \"D:/sn/winports/pkgs/maxima/src/maxima-5.49.0/src/binary-ecl/maxima-package.fas\")" --eval "(format t \"LOADED-OK~%\")" --eval "(ext:quit)" > D:\sn\singular-port\maxima_load_fas2.log 2>&1
echo LOAD_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\maxima_load_fas2.log
dir /b "D:\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\binary-ecl" >> D:\sn\singular-port\maxima_load_fas2.log
