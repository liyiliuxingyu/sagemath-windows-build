@echo off
mkdir "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima" 2>nul
curl.exe -L --retry 2 --max-time 600 -o "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\maxima-5.49.0.tar.gz" "https://mirrors.mit.edu/sage/spkg/upstream/maxima/maxima-5.49.0.tar.gz" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_maxima.log 2>&1
echo MAXIMA_DL=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_maxima.log
