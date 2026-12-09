@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
set "PATH=C:\Program Files\GAP-4.16.1\runtime\bin;C:\Program Files\GAP-4.16.1\runtime\opt\gap-4.16.1\bin;%PATH%"
python -u D:\sn\singular-port\test_gap_libgap2.py > D:\sn\singular-port\test_gap_libgap2.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\sn\singular-port\test_gap_libgap2.log
"C:\Program Files\GAP-4.16.1\runtime\opt\gap-4.16.1\gap.exe" -q -c "Print(1+1);QUIT;" > D:\sn\singular-port\test_gap_exe2.log 2>&1
echo GAP_EXE=%ERRORLEVEL% >> D:\sn\singular-port\test_gap_exe2.log
