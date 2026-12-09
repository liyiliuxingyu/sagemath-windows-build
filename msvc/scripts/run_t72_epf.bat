@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -m sage.doctest --serial --verbose --only-errors src/sage/rings/finite_rings/element_pari_ffelt.pyx > D:\sn\singular-port\t72_epf_verbose.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\t72_epf_verbose.log
