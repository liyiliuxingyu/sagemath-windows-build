@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\winports\pkgs\maxima\src\maxima-5.49.0\src
"D:\sn\winports\ecl\ecl.exe" -norc --eval "(compile-file \"D:/sn/winports/pkgs/maxima/src/maxima-5.49.0/src/maxima-package.lisp\")" --eval "(ext:quit)" > D:\sn\singular-port\maxima_pkg_compile.log 2>&1
echo PKG_COMPILE=%ERRORLEVEL% >> D:\sn\singular-port\maxima_pkg_compile.log
