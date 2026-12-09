@echo off
mkdir "D:\sn\winports\pkgs\maxima" 2>nul
curl.exe -L --retry 2 --max-time 600 -o "D:\sn\winports\pkgs\maxima\maxima-5.49.0.tar.gz" "https://mirrors.mit.edu/sage/spkg/upstream/maxima/maxima-5.49.0.tar.gz" > D:\sn\singular-port\dl_maxima.log 2>&1
echo MAXIMA_DL=%ERRORLEVEL% >> D:\sn\singular-port\dl_maxima.log
