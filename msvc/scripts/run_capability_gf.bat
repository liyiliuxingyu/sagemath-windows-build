@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python -u build_capability.py > capability_build.log 2>&1
echo CAP_BUILD_RC=%ERRORLEVEL% >> capability_build.log
python format_capability.py > capability_format.log 2>&1
echo CAP_FORMAT_RC=%ERRORLEVEL% >> capability_format.log
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_gf_fallback.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gf_fallback.log 2>&1
echo GF_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gf_fallback.log
