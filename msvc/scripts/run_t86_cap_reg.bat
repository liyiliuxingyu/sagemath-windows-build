@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
cmd /c run_capability2.bat > D:\sn\singular-port\t86_capability2.log 2>&1
echo CAP=%ERRORLEVEL% >> D:\sn\singular-port\t86_capability2.log
python -u run_doctest_baseline.py --include src/sage/rings/finite_rings --timeout 300 --tag t86givaro --rerun-failed >> D:\sn\singular-port\t86_regression_finite_rings.log 2>&1
echo REG=%ERRORLEVEL% >> D:\sn\singular-port\t86_regression_finite_rings.log
