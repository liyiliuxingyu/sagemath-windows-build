@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
python -m sage.doctest --help > D:\sn\singular-port\doctest_help.txt 2>&1
echo HELP=%ERRORLEVEL% >> D:\sn\singular-port\doctest_help.txt
