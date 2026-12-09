@echo off
mkdir "D:\sn\winports\innoextract" 2>nul
curl.exe -sS -L --max-time 600 -o "D:\sn\winports\innoextract\innoextract-1.9-windows.zip" "https://gh-proxy.com/https://github.com/dscharrer/innoextract/releases/download/1.9/innoextract-1.9-windows.zip" > D:\sn\singular-port\dl_innoextract.log 2>&1
echo INNO_DL=%ERRORLEVEL% >> D:\sn\singular-port\dl_innoextract.log
Get-Item "D:\sn\winports\innoextract\innoextract-1.9-windows.zip" -ErrorAction SilentlyContinue | Select-Object Length
