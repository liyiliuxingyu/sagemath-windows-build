@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -c "from sage.all import *; print(singular('x^2-1').factorize()); print(singular('x^2-1').factorize().parent())" > D:\sn\singular-port\test_sing_factor.log 2>&1
echo TEST1_RC=%ERRORLEVEL% >> D:\sn\singular-port\test_sing_factor.log
sage -c "from sage.all import *; R1 = singular.ring(0, '(x,y)', 'dp'); f = singular('9*x^16-18*x^13*y^2-9*x^12*y^3+9*x^10*y^4-18*x^11*y^2+36*x^8*y^4+18*x^7*y^5-18*x^5*y^6+9*x^6*y^4-18*x^3*y^6-9*x^2*y^7+9*y^8'); F=f.factorize(); print(F)" > D:\sn\singular-port\test_sing_factor2.log 2>&1
echo TEST2_RC=%ERRORLEVEL% >> D:\sn\singular-port\test_sing_factor2.log
