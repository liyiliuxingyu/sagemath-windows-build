@echo off
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
gap.exe -A -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" -m 64m -q -b -E -x 4096 < test_string.g > gap_string.log 2>&1
echo RC=%ERRORLEVEL% >> gap_string.log
