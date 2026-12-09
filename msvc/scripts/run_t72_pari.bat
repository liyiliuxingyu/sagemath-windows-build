@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -X faulthandler -c "from sage.all import *; p=2**61-1; F=GF(p**2, implementation='pari_ffelt'); print('ok', F)" > D:\sn\singular-port\t72_pari_p61.log 2>&1
echo P_p61=%ERRORLEVEL% >> D:\sn\singular-port\t72_pari_p61.log
python -X faulthandler -c "from sage.all import *; p=2**63-25; F=GF(p**2, implementation='pari_ffelt'); print('ok', F)" > D:\sn\singular-port\t72_pari_p63.log 2>&1
echo P_p63=%ERRORLEVEL% >> D:\sn\singular-port\t72_pari_p63.log
python -X faulthandler -c "from sage.all import *; p=2**64+13; F=GF(p**2, implementation='pari_ffelt'); print('ok', F)" > D:\sn\singular-port\t72_pari_p64.log 2>&1
echo P_p64=%ERRORLEVEL% >> D:\sn\singular-port\t72_pari_p64.log
python -X faulthandler -c "from sage.all import *; p=2**128+51; F=GF(p**2, implementation='pari_ffelt'); print('ok', F)" > D:\sn\singular-port\t72_pari_p128.log 2>&1
echo P_p128=%ERRORLEVEL% >> D:\sn\singular-port\t72_pari_p128.log
python -X faulthandler -c "from sage.all import *; from sage.all import pari; print(pari('ffinit(%s,2)' % (2**64+13)))" > D:\sn\singular-port\t72_pari_pari_ffinit_64.log 2>&1
echo P_pari_ffinit_64=%ERRORLEVEL% >> D:\sn\singular-port\t72_pari_pari_ffinit_64.log
python -X faulthandler -c "from sage.all import *; from sage.all import pari; print(pari('ffinit(%s,2)' % (2**128+51)))" > D:\sn\singular-port\t72_pari_pari_ffinit_128.log 2>&1
echo P_pari_ffinit_128=%ERRORLEVEL% >> D:\sn\singular-port\t72_pari_pari_ffinit_128.log
python -X faulthandler -c "from sage.all import *; from sage.all import pari; print(pari('isprime(%s)' % (2**128+51)))" > D:\sn\singular-port\t72_pari_pari_isprime_128.log 2>&1
echo P_pari_isprime_128=%ERRORLEVEL% >> D:\sn\singular-port\t72_pari_pari_isprime_128.log