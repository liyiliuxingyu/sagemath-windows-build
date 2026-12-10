@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-tmp-dot"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
echo === matrix_space.py ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 src/sage/matrix/matrix_space.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_matrix_space.log 2>&1
echo MS=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_matrix_space.log
echo === matrix0.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 src/sage/matrix/matrix0.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_matrix0.log 2>&1
echo M0=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_matrix0.log
echo === matrix2.pyx ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=900 src/sage/matrix/matrix2.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_matrix2.log 2>&1
echo M2=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_matrix2.log
echo === CI ===
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_ci.bat" --with-check-final > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ci_linbox.log 2>&1
echo CI_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ci_linbox.log