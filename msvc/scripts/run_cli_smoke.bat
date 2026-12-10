@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
echo === PIP === > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log 2>&1
sage -pip --version >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log 2>&1
echo PIP_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log
echo === SH === >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log
sage -sh echo hello-from-sage-sh >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log 2>&1
echo SH_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log
echo === PACKAGE === >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log
sage --package list >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log 2>&1
echo PKG_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log
echo === DOCBUILD HELP === >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log
sage --docbuild --help >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log 2>&1
echo DOCH_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log
echo === HELP === >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log
sage --help >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log 2>&1
echo HELP_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cli_smoke.log
