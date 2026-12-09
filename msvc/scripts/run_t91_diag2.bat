@echo off
echo === gap.exe native test ===
echo Print(1+2); QUIT; | "D:\sn\winports\gap-msvc\gap.exe" -q -b -A -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" -m 64m > D:\sn\singular-port\t91_gapexe_now.log 2>&1
echo GAPEXE_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_gapexe_now.log
type D:\sn\singular-port\t91_gapexe_now.log
echo === c test dll ===
call "D:\sn\singular-port\env_sage_dev.bat" >nul
"%CONDA_PREFIX%\python.exe" -c "import ctypes, os; os.add_dll_directory(r'D:\sn\winports\gap-msvc'); d=ctypes.WinDLL(r'D:\sn\singular-port\t91_test_gapinit2.dll'); print('init:', d.run_gap()); print('eval:', d.eval_gap())" > D:\sn\singular-port\t91_ctest_now.log 2>&1
echo CTEST_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_ctest_now.log
type D:\sn\singular-port\t91_ctest_now.log
echo === memory ===
powershell -NoProfile -Command "$os = Get-CimInstance Win32_OperatingSystem; Write-Output ('freeKB=' + $os.FreePhysicalMemory + ' totalKB=' + $os.TotalVisibleMemorySize + ' commitKB=' + $os.TotalVirtualMemorySize + ' freevirtKB=' + $os.FreeVirtualMemory)"