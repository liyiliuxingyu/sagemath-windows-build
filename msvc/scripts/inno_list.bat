@echo off
"D:\sn\winports\innoextract\innoextract.exe" -l "D:\sn\winports\gap-installer\gap-4.16.1-x86_64.exe" > D:\sn\singular-port\inno_list.log 2>&1
echo INNO_LIST=%ERRORLEVEL% >> D:\sn\singular-port\inno_list.log
