@echo off
call "D:\sn\singular-port\env_sage_dev.bat"
cd /d D:\sn\sage-10.10
"%GAP_PREFIX%\gap.exe" --systemfile "D:\sn\sage-10.10\src\sage\ext_data\gap\kernel-info.g" > D:\sn\singular-port\gap_kernel_info.log 2>&1
echo KI_EXIT=%ERRORLEVEL% >> D:\sn\singular-port\gap_kernel_info.log
