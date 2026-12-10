@echo off
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports
if not exist gsrc mkdir gsrc
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gsrc
if not exist gap-4.16.1.tar.gz (
  curl.exe -L --retry 2 --max-time 2400 -o gap-4.16.1.tar.gz "https://github.com/gap-system/gap/releases/download/v4.16.1/gap-4.16.1.tar.gz" > dl1.log 2>&1
  if errorlevel 1 curl.exe -L --retry 2 --max-time 2400 -o gap-4.16.1.tar.gz "https://github.com/gap-system/gap/archive/refs/tags/v4.16.1.tar.gz" >> dl1.log 2>&1
)
echo DL_RC=%ERRORLEVEL% >> dl1.log
dir gap-4.16.1.tar.gz >> dl1.log 2>&1
if exist gap-4.16.1.tar.gz tar -xzf gap-4.16.1.tar.gz >> extract.log 2>&1
echo TAR_RC=%ERRORLEVEL% >> extract.log
dir >> extract.log 2>&1
