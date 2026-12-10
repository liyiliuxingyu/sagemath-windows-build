@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u conda_fetch.py D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\lrslib lrslib > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t55_lrslib_fetch.log 2>&1
echo FETCH_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t55_lrslib_fetch.log
dir D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\lrslib\Library\bin >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t55_lrslib_fetch.log 2>&1
