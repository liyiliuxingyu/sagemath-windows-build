@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src
"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl\ecl.exe" -norc --eval "(load \"D:/sn/winports/pkgs/maxima/src/maxima-5.49.0/lisp-utils/defsystem.lisp\")" --eval "(mk:add-registry-location \"D:/sn/winports/pkgs/maxima/src/maxima-5.49.0/src/\")" --eval "(mk:oos \"maxima\" :compile :verbose nil)" --eval "(ext:quit)" < nul > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\maxima_build3.log 2>&1
echo MAXIMA_BUILD=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\maxima_build3.log
