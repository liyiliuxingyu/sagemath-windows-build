@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_padic_relaxed.py > D:\sn\singular-port\padic_relaxed_test.log 2>&1
echo PADIC_TEST_RC=%ERRORLEVEL% >> D:\sn\singular-port\padic_relaxed_test.log
sage -t --serial src/sage/misc/functional.py src/sage/misc/cachefunc.pyx src/sage/rings/rational.pyx src/sage/rings/integer_ring.pyx src/sage/rings/rational_field.py > D:\sn\singular-port\t18_final_misc.log 2>&1
echo FINALMISC_RC=%ERRORLEVEL% >> D:\sn\singular-port\t18_final_misc.log
