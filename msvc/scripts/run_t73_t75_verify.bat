@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -X faulthandler -u D:\sn\singular-port\t73_imports.py > D:\sn\singular-port\t73_imports.log 2>&1
echo IMP=%ERRORLEVEL% >> D:\sn\singular-port\t73_imports.log
python -m sage.doctest --serial --timeout 300 src/sage/matrix/args.pyx > D:\sn\singular-port\t75_verify_args.log 2>&1
echo ARGS=%ERRORLEVEL% >> D:\sn\singular-port\t75_verify_args.log
python -m sage.doctest --serial --timeout 300 src/sage/matrix/constructor.pyx > D:\sn\singular-port\t75_verify_constructor.log 2>&1
echo CONS=%ERRORLEVEL% >> D:\sn\singular-port\t75_verify_constructor.log
