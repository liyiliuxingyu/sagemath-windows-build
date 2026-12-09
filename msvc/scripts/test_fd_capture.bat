@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
sage -t --serial src/sage/libs/gap/element.pyx > D:\sn\singular-port\dt_element_exec2.log 2>&1
echo ELEMENT_EXEC2_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_element_exec2.log
sage -t --serial src/sage/misc/sage_timeit.py > D:\sn\singular-port\dt_timeit_sanity.log 2>&1
echo TIMEIT_RC=%ERRORLEVEL% >> D:\sn\singular-port\dt_timeit_sanity.log
