@echo off
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports
if not exist pari-galdata mkdir pari-galdata
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pari-galdata
curl.exe -L --retry 2 --max-time 600 -o galdata.tgz "http://pari.math.u-bordeaux.fr/pub/pari/packages/galdata.tgz" > curl_galdata.log 2>&1
echo CURL_RC=%ERRORLEVEL% >> curl_galdata.log
if exist galdata.tgz tar -xzf galdata.tgz >> curl_galdata.log 2>&1
echo TAR_RC=%ERRORLEVEL% >> curl_galdata.log
dir >> curl_galdata.log
