@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -u D:\sn\singular-port\test_gap_pathsys.py > D:\sn\singular-port\gap_pathsys5.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\gap_pathsys5.log
python -u D:\sn\singular-port\test_gap_exec.py > D:\sn\singular-port\gap_exec_test5.log 2>&1
echo EXEC5_RC=%ERRORLEVEL% >> D:\sn\singular-port\gap_exec_test5.log
cd /d D:\sn\winports\gap-msvc
gap.exe -A -q -b -E -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" "D:/sn/singular-port/exec_dbg2.g" > D:\sn\singular-port\exec_gap_exe3.log 2>&1
echo GAPEXE_RC=%ERRORLEVEL% >> D:\sn\singular-port\exec_gap_exe3.log
echo === EXEC FILE === >> D:\sn\singular-port\exec_gap_exe3.log
type D:\sn\singular-port\exec_dbg2.txt >> D:\sn\singular-port\exec_gap_exe3.log 2>&1
