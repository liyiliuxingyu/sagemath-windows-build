@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
sage --docbuild en/faq html > D:\sn\singular-port\t24_out.txt 2> D:\sn\singular-port\t24_err.txt
echo T24B_EXIT=%ERRORLEVEL%
echo ==== stderr ====
type D:\sn\singular-port\t24_err.txt
echo ==== stdout tail ====
type D:\sn\singular-port\t24_out.txt | more +0 | findstr /N /R "^" | findstr /B /R "[1-9]:\|[1][0-9]:\|[2][0-9]:\"
