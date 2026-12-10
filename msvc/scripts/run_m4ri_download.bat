@echo off
set "D=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\m4ri-old"
if not exist "%D%" mkdir "%D%"
cd /d "%D%"
if not exist m4ri-20200125.conda curl.exe -L --ssl-no-revoke --retry 2 --max-time 900 -o m4ri-20200125.conda "https://conda.anaconda.org/conda-forge/win-64/m4ri-20200125-h4afdad8_1.conda" > dl.log 2>&1
echo DL=%ERRORLEVEL% >> dl.log
if not exist m4ri-20200125.conda goto :done
"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\7zip\bin\7z.exe" x m4ri-20200125.conda -o"%D%\ext" -y > ex7z.log 2>&1
echo EX7Z=%ERRORLEVEL% >> ex7z.log
dir "%D%\ext" >> ex7z.log 2>&1
:done
