@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
python "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install_gftables.py" %* > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install_gftables.log 2>&1
echo GF_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install_gftables.log
type D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install_gftables.log
