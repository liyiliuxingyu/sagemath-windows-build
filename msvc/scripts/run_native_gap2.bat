@echo off
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
gap.exe -A -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" -m 64m -q -E --nointeract -x 4096 < test_input.g > gap_run2.log 2>&1
echo GAP_RC=%ERRORLEVEL% >> gap_run2.log
