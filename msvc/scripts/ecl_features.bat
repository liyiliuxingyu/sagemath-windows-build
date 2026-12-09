@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
"D:\sn\winports\ecl\ecl.exe" -norc --eval "(print (list (find :msvc *features*) (find :windows *features*) (lisp-implementation-version)))" --eval "(quit)" > D:\sn\singular-port\ecl_features.log 2>&1
