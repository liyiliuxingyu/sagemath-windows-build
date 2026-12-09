@echo off
cd /d D:\sn\winports\innoextract
"D:\sn\winports\7zip\bin\7z.exe" x -y "innoextract-1.9-windows.zip" > D:\sn\singular-port\inno_unzip.log 2>&1
echo UNZIP=%ERRORLEVEL% >> D:\sn\singular-port\inno_unzip.log
dir /b /s innoextract.exe >> D:\sn\singular-port\inno_unzip.log 2>&1
