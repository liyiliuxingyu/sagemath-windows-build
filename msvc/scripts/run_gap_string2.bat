@echo off
cd /d D:\sn\winports\gap-msvc
gap.exe -A -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" -m 64m -q -b -E < test_string2.g > gap_string2.log 2>&1
echo RC=%ERRORLEVEL% >> gap_string2.log
