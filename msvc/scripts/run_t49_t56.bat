@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
set "CHECK_TIMEOUT=180"
python -u check_final.py > D:\sn\singular-port\t49_check_final2.log 2>&1
echo CHECKFINAL_RC=%ERRORLEVEL% >> D:\sn\singular-port\t49_check_final2.log
cd /d D:\sn\sage-10.10
python -u -c "import sage.all as sage; x=sage.var('x'); print(((x+1)**3).expand(), sage.diff(x**3,x), sage.sin(x).subs(x=1).n())" > D:\sn\singular-port\t56_symbolic.log 2>&1
echo SYM_RC=%ERRORLEVEL% >> D:\sn\singular-port\t56_symbolic.log
python -u -c "import sage.all as sage; print(sage.gamma(5), sage.bessel_J(1,2).n(), sage.zeta(2))" > D:\sn\singular-port\t56_special.log 2>&1
echo SPEC_RC=%ERRORLEVEL% >> D:\sn\singular-port\t56_special.log
