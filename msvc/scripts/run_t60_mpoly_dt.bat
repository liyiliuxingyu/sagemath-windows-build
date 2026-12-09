@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/rings/polynomial/multi_polynomial_libsingular.pyx > D:\sn\singular-port\t60_mpoly_doctest.log 2>&1
echo MPOLY_DT=%ERRORLEVEL% >> D:\sn\singular-port\t60_mpoly_doctest.log
