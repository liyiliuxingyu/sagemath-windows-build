@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/misc src/sage/structure --timeout 600 --tag expectedconvert --rerun-failed > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t58_expected_convert.log 2>&1
echo EC_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t58_expected_convert.log
