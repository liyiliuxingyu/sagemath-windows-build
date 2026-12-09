@echo off
set ROOT=D:\sn\portable-test
if not exist %ROOT%\singular-port\install mklink /J %ROOT%\singular-port\install D:\sn\singular-port\install >nul
echo === gftables presence in bundle install ===
if exist %ROOT%\singular-port\install\share\singular\gftables\64 (echo GFTABLES_OK) else (echo GFTABLES_MISSING)
echo === REAL --version from simulated root ===
call %ROOT%\singular-port\portable_sage.bat --version
echo VERSION_RC=%ERRORLEVEL%
echo === REAL computation from simulated root ===
call %ROOT%\singular-port\portable_sage.bat -c "from sage.all import *; print(factor(2**64-1)); print(N(pi, 20))"
echo COMPUTE_RC=%ERRORLEVEL%
