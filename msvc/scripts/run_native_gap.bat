@echo off
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
gap.exe -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" -q -b -T < test_input.g > gap_run1.log 2>&1
echo GAP_RC=%ERRORLEVEL% >> gap_run1.log
