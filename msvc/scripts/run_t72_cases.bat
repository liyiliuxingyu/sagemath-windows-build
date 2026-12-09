@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -X faulthandler -c "from sage.all import *; F=GF(2**64+13); print('ok', F)" > D:\sn\singular-port\t72_case_a_gf_p64.log 2>&1
echo CASE_a_gf_p64=%ERRORLEVEL% >> D:\sn\singular-port\t72_case_a_gf_p64.log
python -X faulthandler -c "from sage.all import *; p=2**64+13; F=GF(p**2); print('ok', F)" > D:\sn\singular-port\t72_case_b_gf_p64sq.log 2>&1
echo CASE_b_gf_p64sq=%ERRORLEVEL% >> D:\sn\singular-port\t72_case_b_gf_p64sq.log
python -X faulthandler -c "from sage.all import *; F=GF(2**32+15); print('ok', F)" > D:\sn\singular-port\t72_case_c_gf_p32.log 2>&1
echo CASE_c_gf_p32=%ERRORLEVEL% >> D:\sn\singular-port\t72_case_c_gf_p32.log
python -X faulthandler -c "from sage.all import *; p=2**32+15; F=GF(p**2); print('ok', F)" > D:\sn\singular-port\t72_case_d_gf_p32sq.log 2>&1
echo CASE_d_gf_p32sq=%ERRORLEVEL% >> D:\sn\singular-port\t72_case_d_gf_p32sq.log
python -X faulthandler -c "from sage.all import *; p=2**128+51; F=GF(p**2, implementation='pari_ffelt'); print('ok', F)" > D:\sn\singular-port\t72_case_e_gf_p128sq_ffelt.log 2>&1
echo CASE_e_gf_p128sq_ffelt=%ERRORLEVEL% >> D:\sn\singular-port\t72_case_e_gf_p128sq_ffelt.log
python -X faulthandler -c "from sage.all import *; p=2**16+1; F=GF(p**2); print('ok', F)" > D:\sn\singular-port\t72_case_f_gf_p16sq.log 2>&1
echo CASE_f_gf_p16sq=%ERRORLEVEL% >> D:\sn\singular-port\t72_case_f_gf_p16sq.log