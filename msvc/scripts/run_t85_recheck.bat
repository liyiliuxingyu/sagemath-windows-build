@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
python -m sage.doctest --serial src/sage/rings/polynomial/polynomial_zmod_flint.pyx > D:\sn\singular-port\t85_zmod_recheck.log 2>&1
echo ZM=%ERRORLEVEL% >> D:\sn\singular-port\t85_zmod_recheck.log
python -u D:\sn\singular-port\t85_min.py > D:\sn\singular-port\t85_min2.log 2>&1
echo MIN2=%ERRORLEVEL% >> D:\sn\singular-port\t85_min2.log
