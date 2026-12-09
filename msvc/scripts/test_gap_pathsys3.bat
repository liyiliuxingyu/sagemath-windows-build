@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_gap_pathsys.py > D:\sn\singular-port\gap_pathsys3.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\gap_pathsys3.log
python -u D:\sn\singular-port\test_gap_exec.py > D:\sn\singular-port\gap_exec_test3.log 2>&1
echo EXEC3_RC=%ERRORLEVEL% >> D:\sn\singular-port\gap_exec_test3.log
