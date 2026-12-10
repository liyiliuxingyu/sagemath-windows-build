@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-tmp-dot"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
echo === core CI ===
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\run_ci.bat" --with-check-final > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_ci.log 2>&1
echo CI_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_ci.log
echo === matrix2 rerun after multimodular fix ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 src/sage/matrix/matrix2.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_matrix2_after.log 2>&1
echo M2_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\survey_matrix2_after.log