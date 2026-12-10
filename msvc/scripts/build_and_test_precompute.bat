@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -m mesonbuild.mesonmain compile -C build/cp312 > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_cachefunc2.log 2>&1
echo BUILD2_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_cachefunc2.log
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
python -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_precompute.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_precompute2.log 2>&1
echo PRE2_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\test_precompute2.log
