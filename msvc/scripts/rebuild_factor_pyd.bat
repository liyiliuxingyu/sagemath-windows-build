@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
ninja -C build/cp312 "src/sage/rings/polynomial/multi_polynomial_libsingular.cp312-win_amd64.pyd" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\rebuild_factor_pyd.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\rebuild_factor_pyd.log
