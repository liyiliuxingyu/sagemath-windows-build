@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_t53_gap_packages.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t53_gap_packages.log 2>&1
echo T53_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t53_gap_packages.log
