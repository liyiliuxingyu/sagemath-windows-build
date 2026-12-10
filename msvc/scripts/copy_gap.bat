@echo off
robocopy "C:\Program Files\GAP-4.16.1" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap" /E /NFL /NDL /NJH /NJS /R:1 /W:1 > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\copy_gap.log 2>&1
echo ROBO=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\copy_gap.log
