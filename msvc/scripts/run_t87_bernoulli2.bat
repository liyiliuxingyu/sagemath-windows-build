@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/rings/bernoulli_mod_p.cp312-win_amd64.pyd" > D:\sn\singular-port\t87_rebuild2.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t87_rebuild2.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
python -u D:\sn\singular-port\t87_bernoulli_test.py > D:\sn\singular-port\t87_bernoulli_test2.log 2>&1
echo TEST=%ERRORLEVEL% >> D:\sn\singular-port\t87_bernoulli_test2.log
python -m sage.doctest --serial --timeout 300 src/sage/rings/bernoulli_mod_p.pyx > D:\sn\singular-port\t87_dt_bernoulli.log 2>&1
echo DT=%ERRORLEVEL% >> D:\sn\singular-port\t87_dt_bernoulli.log
