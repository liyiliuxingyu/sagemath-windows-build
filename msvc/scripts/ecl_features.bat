@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl\ecl.exe" -norc --eval "(print (list (find :msvc *features*) (find :windows *features*) (lisp-implementation-version)))" --eval "(quit)" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ecl_features.log 2>&1
