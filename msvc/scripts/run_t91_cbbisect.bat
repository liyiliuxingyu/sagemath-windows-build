@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
echo === smoke_cmark_perr ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\smoke_cmark_perr.py > D:\sn\singular-port\smoke_cmark_perr.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\smoke_cmark_perr.log
echo === smoke_pmark_cerr ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\smoke_pmark_cerr.py > D:\sn\singular-port\smoke_pmark_cerr.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\smoke_pmark_cerr.log
echo === smoke_cerr_only ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\smoke_cerr_only.py > D:\sn\singular-port\smoke_cerr_only.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\smoke_cerr_only.log