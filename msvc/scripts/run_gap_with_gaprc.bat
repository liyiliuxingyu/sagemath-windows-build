@echo off
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
echo 1+1; > test_input.g
gap.exe -A -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" -m 64m -q -E --nointeract -x 4096 "D:/sn/sage-10.10/src/sage/libs/gap/sage.gaprc" < test_input.g > gap_run_gaprc.log 2>&1
echo RC=%ERRORLEVEL% >> gap_run_gaprc.log
