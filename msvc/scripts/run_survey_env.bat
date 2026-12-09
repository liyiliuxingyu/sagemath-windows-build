@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
"%CONDA_PREFIX%\python.exe" -u D:\sn\singular-port\survey_env_check.py > D:\sn\singular-port\survey_env_check.log 2>&1
echo === multi_modular doctest ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=300 src/sage/arith/multi_modular.pyx > D:\sn\singular-port\survey_mm_dt.log 2>&1
echo MM_DT=%ERRORLEVEL% >> D:\sn\singular-port\survey_mm_dt.log
type D:\sn\singular-port\survey_env_check.log
type D:\sn\singular-port\survey_mm_dt.log | findstr /C:"failed" /C:"passed" /C:"MM_DT="