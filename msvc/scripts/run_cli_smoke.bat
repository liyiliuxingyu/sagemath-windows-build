@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
echo === PIP === > D:\sn\singular-port\cli_smoke.log 2>&1
sage -pip --version >> D:\sn\singular-port\cli_smoke.log 2>&1
echo PIP_RC=%ERRORLEVEL% >> D:\sn\singular-port\cli_smoke.log
echo === SH === >> D:\sn\singular-port\cli_smoke.log
sage -sh echo hello-from-sage-sh >> D:\sn\singular-port\cli_smoke.log 2>&1
echo SH_RC=%ERRORLEVEL% >> D:\sn\singular-port\cli_smoke.log
echo === PACKAGE === >> D:\sn\singular-port\cli_smoke.log
sage --package list >> D:\sn\singular-port\cli_smoke.log 2>&1
echo PKG_RC=%ERRORLEVEL% >> D:\sn\singular-port\cli_smoke.log
echo === DOCBUILD HELP === >> D:\sn\singular-port\cli_smoke.log
sage --docbuild --help >> D:\sn\singular-port\cli_smoke.log 2>&1
echo DOCH_RC=%ERRORLEVEL% >> D:\sn\singular-port\cli_smoke.log
echo === HELP === >> D:\sn\singular-port\cli_smoke.log
sage --help >> D:\sn\singular-port\cli_smoke.log 2>&1
echo HELP_RC=%ERRORLEVEL% >> D:\sn\singular-port\cli_smoke.log
