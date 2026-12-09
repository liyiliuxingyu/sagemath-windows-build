@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -m sage.doctest --serial --verbose --only-errors src/sage/rings/polynomial/polynomial_zmod_flint.pyx > D:\sn\singular-port\t85_zmod_verbose.log 2>&1
echo ZV=%ERRORLEVEL% >> D:\sn\singular-port\t85_zmod_verbose.log
