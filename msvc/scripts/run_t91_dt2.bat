@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=300 src/sage/libs/gap/util.pyx > D:\sn\singular-port\t91_dt2_util.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_dt2_util.log
type D:\sn\singular-port\t91_dt2_util.log