@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
facttest2.exe > facttest2_run.log 2>&1
echo F2_RC=%ERRORLEVEL% >> facttest2_run.log
facttest.exe > facttest_run.log 2>&1
echo F1_RC=%ERRORLEVEL% >> facttest_run.log
