@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/rings/polynomial/multi_polynomial_libsingular.cp312-win_amd64.pyd" > D:\sn\singular-port\rebuild_factor_pyd3.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\rebuild_factor_pyd3.log
if errorlevel 1 goto :done
python -c "from sage.all import *; R=PolynomialRing(QQ,'x,y'); x,y=R.gens(); g=9*x**16-18*x**13*y**2-9*x**12*y**3+9*x**10*y**4-18*x**11*y**2+36*x**8*y**4+18*x**7*y**5-18*x**5*y**6+9*x**6*y**4-18*x**3*y**6-9*x**2*y**7+9*y**8; print(g.factor())" > D:\sn\singular-port\factor_retry_quick2.log 2>&1
echo FACT=%ERRORLEVEL% >> D:\sn\singular-port\factor_retry_quick2.log
sage -t --serial src/sage/interfaces/gap.py > D:\sn\singular-port\t50_gap_dt2.log 2>&1
echo GAPDT=%ERRORLEVEL% >> D:\sn\singular-port\t50_gap_dt2.log
:done
