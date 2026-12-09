@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t87_case_a_bernmm.py > D:\sn\singular-port\t87_case_a_bernmm.log 2>&1
echo C_a_bernmm=%ERRORLEVEL% >> D:\sn\singular-port\t87_case_a_bernmm.log
python -X faulthandler -u D:\sn\singular-port\t87_case_b_ntl.py > D:\sn\singular-port\t87_case_b_ntl.log 2>&1
echo C_b_ntl=%ERRORLEVEL% >> D:\sn\singular-port\t87_case_b_ntl.log
python -X faulthandler -u D:\sn\singular-port\t87_case_c_bernoulli.py > D:\sn\singular-port\t87_case_c_bernoulli.log 2>&1
echo C_c_bernoulli=%ERRORLEVEL% >> D:\sn\singular-port\t87_case_c_bernoulli.log
python -X faulthandler -u D:\sn\singular-port\t87_case_d_verify.py > D:\sn\singular-port\t87_case_d_verify.log 2>&1
echo C_d_verify=%ERRORLEVEL% >> D:\sn\singular-port\t87_case_d_verify.log
python -X faulthandler -u D:\sn\singular-port\t87_case_e_division.py > D:\sn\singular-port\t87_case_e_division.log 2>&1
echo C_e_division=%ERRORLEVEL% >> D:\sn\singular-port\t87_case_e_division.log