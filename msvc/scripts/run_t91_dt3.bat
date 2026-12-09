@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=300 src/sage/libs/gap/libgap.pyx > D:\sn\singular-port\t91_dt2_libgap.log 2>&1
"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Scripts\sage.exe" -t --timeout=300 src/sage/libs/gap/element.pyx > D:\sn\singular-port\t91_dt2_element.log 2>&1
echo === libgap failure ===
Select-String -Path "D:\sn\singular-port\t91_dt2_libgap.log" -Pattern "Failed example" -Context 0,12 | ForEach-Object { $_.Line; $_.Context.PostContext }
echo === element failure ===
Select-String -Path "D:\sn\singular-port\t91_dt2_element.log" -Pattern "Failed example" -Context 0,14 | ForEach-Object { $_.Line; $_.Context.PostContext }