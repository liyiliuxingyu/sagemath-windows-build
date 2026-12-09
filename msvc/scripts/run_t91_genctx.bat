@echo off
cd /d D:\sn\sage-10.10
set "F=build\cp312\src\sage\libs\gap\util.cp312-win_amd64.pyd.p\src\sage\libs\gap\util.pyx.c"
powershell -NoProfile -Command "$lines = Get-Content $env:F; $lines[7940..8015] | ForEach-Object { $_ }" > D:\sn\singular-port\t91_genctx.txt 2>&1
type D:\sn\singular-port\t91_genctx.txt