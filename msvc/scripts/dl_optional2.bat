@echo off
mkdir "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\coxeter3" 2>nul
mkdir "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\libbraiding" 2>nul
mkdir "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\sirocco" 2>nul
mkdir "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\mcqd" 2>nul
curl.exe -L --retry 2 --max-time 300 -o "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\coxeter3\coxeter-8ac9c.tar.bz2" "https://mirrors.mit.edu/sage/spkg/upstream/coxeter/coxeter-8ac9c71723c8ca57a836d6381aed125261e44e9e.tar.bz2" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_coxeter.log 2>&1
echo COXETER_DL=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_coxeter.log
curl.exe -L --retry 2 --max-time 300 -o "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\libbraiding\libbraiding-1.3.2.tar.gz" "https://mirrors.mit.edu/sage/spkg/upstream/libbraiding/libbraiding-1.3.2-actually-1.3.2.tar.gz" >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_coxeter.log 2>&1
echo BRAID_DL=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_coxeter.log
curl.exe -L --retry 2 --max-time 300 -o "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\sirocco\libsirocco-2.1.1.tar.gz" "https://mirrors.mit.edu/sage/spkg/upstream/sirocco/libsirocco-2.1.1.tar.gz" >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_coxeter.log 2>&1
echo SIROCCO_DL=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_coxeter.log
curl.exe -L --retry 2 --max-time 300 -o "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\mcqd\mcqd-1.0.tar.bz2" "https://mirrors.mit.edu/sage/spkg/upstream/mcqd/mcqd-1.0.tar.bz2" >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_coxeter.log 2>&1
echo MCQ D_DL=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dl_coxeter.log
