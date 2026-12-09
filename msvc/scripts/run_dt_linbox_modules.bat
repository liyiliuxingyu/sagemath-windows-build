@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === matrix_modn_dense_float ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 src/sage/matrix/matrix_modn_dense_float.pyx > D:\sn\singular-port\dt_modn_float.log 2>&1
echo F=%ERRORLEVEL% >> D:\sn\singular-port\dt_modn_float.log
echo === matrix_modn_dense_double ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 src/sage/matrix/matrix_modn_dense_double.pyx > D:\sn\singular-port\dt_modn_double.log 2>&1
echo D=%ERRORLEVEL% >> D:\sn\singular-port\dt_modn_double.log
echo === matrix_rational_sparse ===
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 src/sage/matrix/matrix_rational_sparse.pyx > D:\sn\singular-port\dt_rational_sparse.log 2>&1
echo R=%ERRORLEVEL% >> D:\sn\singular-port\dt_rational_sparse.log