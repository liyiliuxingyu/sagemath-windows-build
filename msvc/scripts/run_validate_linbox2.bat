@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=600 src/sage/matrix/matrix_space.py > D:\sn\singular-port\dt_matrix_space2.log 2>&1
echo MS=%ERRORLEVEL% >> D:\sn\singular-port\dt_matrix_space2.log
call "D:\sn\singular-port\run_ci.bat" --with-check-final > D:\sn\singular-port\ci_linbox2.log 2>&1
echo CI_RC=%ERRORLEVEL% >> D:\sn\singular-port\ci_linbox2.log