@echo off
set "D=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linalg-src"
if not exist "%D%" mkdir "%D%"
cd /d "%D%"
if not exist givaro-4.2.0.tar.gz curl.exe -L --ssl-no-revoke --retry 2 --max-time 1800 -o givaro-4.2.0.tar.gz "https://github.com/linbox-team/givaro/releases/download/v4.2.0/givaro-4.2.0.tar.gz" > dl_givaro.log 2>&1
echo GIV_RC=%ERRORLEVEL% >> dl_givaro.log
if not exist fflas-ffpack-2.5.0.tar.gz curl.exe -L --ssl-no-revoke --retry 2 --max-time 1800 -o fflas-ffpack-2.5.0.tar.gz "https://github.com/linbox-team/fflas-ffpack/releases/download/v2.5.0/fflas-ffpack-2.5.0.tar.gz" > dl_fflas.log 2>&1
echo FFL_RC=%ERRORLEVEL% >> dl_fflas.log
if not exist linbox-1.7.0.tar.gz curl.exe -L --ssl-no-revoke --retry 2 --max-time 1800 -o linbox-1.7.0.tar.gz "https://github.com/linbox-team/linbox/releases/download/v1.7.0/linbox-1.7.0.tar.gz" > dl_linbox.log 2>&1
echo LBX_RC=%ERRORLEVEL% >> dl_linbox.log
dir >> dl_all.log 2>&1
