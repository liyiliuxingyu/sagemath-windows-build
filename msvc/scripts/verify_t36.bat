@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/libs/gap/util.pyx src/sage/libs/gap/libgap.pyx > D:\sn\singular-port\dt_gap_after_exec.log 2>&1
echo GAPAFTER_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_gap_after_exec.log
sage -t --serial src/sage/misc/functional.py > D:\sn\singular-port\dt_functional_after.log 2>&1
echo FUNC_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_functional_after.log
