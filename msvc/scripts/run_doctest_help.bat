@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -m sage.doctest --help > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_help.txt 2>&1
echo HELP=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_help.txt
