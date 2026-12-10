@echo off
set "D=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\m4rie-src"
if not exist "%D%" mkdir "%D%"
cd /d "%D%"
if not exist m4rie-20250128.tar.gz curl.exe -L --ssl-no-revoke --retry 2 --max-time 900 -o m4rie-20250128.tar.gz "https://github.com/malb/m4rie/releases/download/20250128/m4rie-20250128.tar.gz" > dl.log 2>&1
echo DL=%ERRORLEVEL% >> dl.log
if not exist m4rie-20250128.tar.gz goto :done
tar -xzf m4rie-20250128.tar.gz >> dl.log 2>&1
echo TAR=%ERRORLEVEL% >> dl.log
dir >> dl.log 2>&1
:done
