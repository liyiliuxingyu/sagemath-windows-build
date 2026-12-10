@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
python -m mesonbuild.mesonmain compile -C build/cp312 > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_cachefunc.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_cachefunc.log
