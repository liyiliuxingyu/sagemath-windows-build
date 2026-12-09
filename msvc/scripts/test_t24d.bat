@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
if exist D:\sn\singular-port\cli_calls.log del D:\sn\singular-port\cli_calls.log
set SAGE_CLI_DEBUG=1
sage --docbuild en/faq html > D:\sn\singular-port\t24d_out.txt 2> D:\sn\singular-port\t24d_err.txt
echo T24D_EXIT=%ERRORLEVEL%
echo ==== calls log ====
type D:\sn\singular-port\cli_calls.log
echo ==== err tail ====
type D:\sn\singular-port\t24d_err.txt
