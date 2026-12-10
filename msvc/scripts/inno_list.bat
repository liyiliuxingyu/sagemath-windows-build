@echo off
"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\innoextract\innoextract.exe" -l "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-installer\gap-4.16.1-x86_64.exe" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\inno_list.log 2>&1
echo INNO_LIST=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\inno_list.log
