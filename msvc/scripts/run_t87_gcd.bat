@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t87_gcd1.py > D:\sn\singular-port\t87_gcd1.log 2>&1
echo C=gcd1 %ERRORLEVEL% >> D:\sn\singular-port\t87_gcd1.log
python -X faulthandler -u D:\sn\singular-port\t87_frac1.py > D:\sn\singular-port\t87_frac1.log 2>&1
echo C=frac1 %ERRORLEVEL% >> D:\sn\singular-port\t87_frac1.log
python -X faulthandler -u D:\sn\singular-port\t87_frac2.py > D:\sn\singular-port\t87_frac2.log 2>&1
echo C=frac2 %ERRORLEVEL% >> D:\sn\singular-port\t87_frac2.log
python -X faulthandler -u D:\sn\singular-port\t87_gcd2.py > D:\sn\singular-port\t87_gcd2.log 2>&1
echo C=gcd2 %ERRORLEVEL% >> D:\sn\singular-port\t87_gcd2.log