@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\probe_core_gaps3.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\probe_core_gaps3.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\probe_core_gaps3.log
