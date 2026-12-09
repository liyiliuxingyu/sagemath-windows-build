@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === core CI ===
call "D:\sn\singular-port\run_ci.bat" --with-check-final > D:\sn\singular-port\survey_ci.log 2>&1
echo CI_RC=%ERRORLEVEL% >> D:\sn\singular-port\survey_ci.log
echo === matrix2 rerun after multimodular fix ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 src/sage/matrix/matrix2.pyx > D:\sn\singular-port\survey_matrix2_after.log 2>&1
echo M2_RC=%ERRORLEVEL% >> D:\sn\singular-port\survey_matrix2_after.log