@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -c "from sage.all import *; F=GF(8); print('ok', F)" > D:\sn\singular-port\t85_case_gf8.log 2>&1
echo C_gf8=%ERRORLEVEL% >> D:\sn\singular-port\t85_case_gf8.log
python -X faulthandler -c "from sage.all import *; F=GF(65537**2); print('ok', F)" > D:\sn\singular-port\t85_case_gf65537sq.log 2>&1
echo C_gf65537sq=%ERRORLEVEL% >> D:\sn\singular-port\t85_case_gf65537sq.log
python -X faulthandler -c "from sage.all import *; F=GF(65537**2, implementation='pari_ffelt'); print('ok', F)" > D:\sn\singular-port\t85_case_gf65537sq_ffelt.log 2>&1
echo C_gf65537sq_ffelt=%ERRORLEVEL% >> D:\sn\singular-port\t85_case_gf65537sq_ffelt.log
python -X faulthandler -c "from sage.all import *; F=GF(17**2, implementation='pari_ffelt'); print('ok', F)" > D:\sn\singular-port\t85_case_gf17sq_ffelt.log 2>&1
echo C_gf17sq_ffelt=%ERRORLEVEL% >> D:\sn\singular-port\t85_case_gf17sq_ffelt.log
python -X faulthandler -c "from sage.all import *; F=GF(2**8, implementation='pari_ffelt'); print('ok', F)" > D:\sn\singular-port\t85_case_gf256_ffelt.log 2>&1
echo C_gf256_ffelt=%ERRORLEVEL% >> D:\sn\singular-port\t85_case_gf256_ffelt.log
python -X faulthandler -c "from sage.all import *; F=GF(4, implementation='pari_ffelt'); print('ok', F)" > D:\sn\singular-port\t85_case_gf4_ffelt.log 2>&1
echo C_gf4_ffelt=%ERRORLEVEL% >> D:\sn\singular-port\t85_case_gf4_ffelt.log