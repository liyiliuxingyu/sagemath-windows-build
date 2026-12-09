@echo off
del /q D:\sn\singular-port\gap_p1.bin D:\sn\singular-port\gap_p2.bin 2>nul
curl.exe -sS -L --max-time 60 -r 0-2048 -o D:\sn\singular-port\gap_p1.bin "https://gh-proxy.com/https://github.com/gap-system/gap/releases/download/v4.16.1/gap-4.16.1-x86_64.exe" > D:\sn\singular-port\gap_p1.log 2>&1
echo P1=%ERRORLEVEL% >> D:\sn\singular-port\gap_p1.log
curl.exe -sS -L --max-time 60 -r 0-2048 -o D:\sn\singular-port\gap_p2.bin "https://ghfast.top/https://github.com/gap-system/gap/releases/download/v4.16.1/gap-4.16.1-x86_64.exe" > D:\sn\singular-port\gap_p2.log 2>&1
echo P2=%ERRORLEVEL% >> D:\sn\singular-port\gap_p2.log
curl.exe -sS -L --max-time 60 -r 0-2048 -o D:\sn\singular-port\gap_p3.bin "https://ghproxy.net/https://github.com/gap-system/gap/releases/download/v4.16.1/gap-4.16.1-x86_64.exe" > D:\sn\singular-port\gap_p3.log 2>&1
echo P3=%ERRORLEVEL% >> D:\sn\singular-port\gap_p3.log
