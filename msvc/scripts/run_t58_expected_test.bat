@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u run_doctest_baseline.py --include src/sage/misc/temporary_file.py --timeout 300 --tag expectedtest --rerun-failed > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t58_expected_test.log 2>&1
echo ET_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t58_expected_test.log
