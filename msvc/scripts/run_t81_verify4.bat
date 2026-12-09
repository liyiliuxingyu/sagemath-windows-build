@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -m sage.doctest --serial --timeout 120 src/sage/misc/sage_ostools.pyx > D:\sn\singular-port\t81_verify_ostools.log 2>&1
echo OS=%ERRORLEVEL% >> D:\sn\singular-port\t81_verify_ostools.log
python -m sage.doctest --serial --timeout 300 src/sage/misc/sageinspect.py > D:\sn\singular-port\t81_verify4_sageinspect.log 2>&1
echo SI=%ERRORLEVEL% >> D:\sn\singular-port\t81_verify4_sageinspect.log
