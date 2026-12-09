@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
echo ==== help check ====
sage --help | findstr /C:"Compatibility commands"
echo HELP=%ERRORLEVEL%
echo ==== docbuild html ====
sage --docbuild en/faq html > D:\sn\singular-port\t24f_out.txt 2> D:\sn\singular-port\t24f_err.txt
echo T24F_EXIT=%ERRORLEVEL%
echo ==== stderr tail ====
type D:\sn\singular-port\t24f_err.txt
echo ==== stdout tail ====
type D:\sn\singular-port\t24f_out.txt
