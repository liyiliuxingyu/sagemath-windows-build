@echo off
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gsrc
curl.exe -L --ssl-no-revoke --retry 2 --max-time 3600 -o gap-4.16.1.tar.gz "https://github.com/gap-system/gap/releases/download/v4.16.1/gap-4.16.1.tar.gz" > dl2.log 2>&1
echo DL2_RC=%ERRORLEVEL% >> dl2.log
dir gap-4.16.1.tar.gz >> dl2.log 2>&1
if exist gap-4.16.1.tar.gz tar -xzf gap-4.16.1.tar.gz >> extract2.log 2>&1
echo TAR2_RC=%ERRORLEVEL% >> extract2.log
