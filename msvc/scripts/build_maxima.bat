@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src
set "ECL=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl\ecl.exe"
"%ECL%" -norc --eval "(load \"D:/sn/winports/pkgs/maxima/src/maxima-5.49.0/lisp-utils/defsystem.lisp\")" --eval "(mk:add-registry-location \"D:/sn/winports/pkgs/maxima/src/maxima-5.49.0/src/\")" --eval "(mk:oos \"maxima\" :compile :verbose nil)" --eval "(build-maxima-lib)" --eval "(ext:quit)" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\maxima_build.log 2>&1
echo MAXIMA_BUILD=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\maxima_build.log
