@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_t53_gap_packages.py > D:\sn\singular-port\t53_gap_packages.log 2>&1
echo T53_RC=%ERRORLEVEL% >> D:\sn\singular-port\t53_gap_packages.log
