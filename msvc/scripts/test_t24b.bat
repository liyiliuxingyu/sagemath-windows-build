@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
echo ==== docbuild -D ====
sage --docbuild -D > D:\sn\singular-port\doclist.txt 2> D:\sn\singular-port\doclist.err.txt
echo D_EXIT=%ERRORLEVEL%
echo ==== stderr ====
type D:\sn\singular-port\doclist.err.txt
echo ==== stdout head ====
findstr /N /R "^" D:\sn\singular-port\doclist.txt | findstr /B /R "[1-5]:"
echo ==== stdout line count ====
find /C /V "" D:\sn\singular-port\doclist.txt
