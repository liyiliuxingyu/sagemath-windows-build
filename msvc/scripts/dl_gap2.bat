@echo off
cd /d D:\sn\winports\gap-installer
curl.exe -sS -L -C - --max-time 2400 -o "gap-4.16.1-x86_64.exe" "https://gh-proxy.com/https://github.com/gap-system/gap/releases/download/v4.16.1/gap-4.16.1-x86_64.exe" > D:\sn\singular-port\dl_gap2.log 2>&1
echo GAP_DL2=%ERRORLEVEL% >> D:\sn\singular-port\dl_gap2.log
