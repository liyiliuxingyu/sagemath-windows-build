@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -m sage.doctest --serial --timeout 300 src/sage/structure/sage_object.pyx > D:\sn\singular-port\t81_verify3_sage_object.log 2>&1
echo SO=%ERRORLEVEL% >> D:\sn\singular-port\t81_verify3_sage_object.log
python -m sage.doctest --serial --timeout 300 src/sage/misc/sageinspect.py > D:\sn\singular-port\t81_verify3_sageinspect.log 2>&1
echo SI=%ERRORLEVEL% >> D:\sn\singular-port\t81_verify3_sageinspect.log
