@echo off
del /q "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\coxeter3\coxeter-8ac9c.tar.bz2" 2>nul
curl.exe -L --retry 3 --max-time 300 -o "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\coxeter3\coxeter-8ac9c.tar.bz2" "https://mirrors.mit.edu/sage/spkg/upstream/coxeter3/coxeter-8ac9c71723c8ca57a836d6381aed125261e44e9e.tar.bz2" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_coxeter3.log 2>&1
echo COXETER_DL=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_coxeter3.log
