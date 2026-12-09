@echo off
"D:\sn\winports\7zip\bin\7z.exe" l "D:\sn\winports\gap-installer\gap-4.16.1-x86_64.exe" > D:\sn\singular-port\7z_list_gap.log 2>&1
echo LIST_RC=%ERRORLEVEL% >> D:\sn\singular-port\7z_list_gap.log
