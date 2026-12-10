@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
python -m pip install --no-input phitigra dot2tex database_cubic_hecke sloane_database > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\pip_t14.log 2>&1
echo PIP1=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\pip_t14.log
python -m pip install --no-input graph_genus >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\pip_t14.log 2>&1
echo PIP2=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\pip_t14.log
