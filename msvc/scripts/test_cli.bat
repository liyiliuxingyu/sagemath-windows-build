@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\sage-10.10
sage --version > D:\sn\singular-port\CLI_TEST.log 2>&1
sage -c "print(integral(x*x,x)); print(GF(16).order()); print(matrix([[1,2],[3,4]]).det())" >> D:\sn\singular-port\CLI_TEST.log 2>&1
echo CLI_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\CLI_TEST.log
