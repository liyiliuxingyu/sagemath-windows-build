@echo off
mkdir "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-installer" 2>nul
curl.exe -L --retry 3 --max-time 1200 -o "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-installer\gap-4.16.1-x86_64.exe" "https://gh-proxy.com/https://github.com/gap-system/gap/releases/download/v4.16.1/gap-4.16.1-x86_64.exe" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_gap.log 2>&1
echo GAP_DL=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_gap.log
