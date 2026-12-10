@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
gap.exe -A -q -b -E -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" "D:/sn/singular-port/env_dbg.g" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_dbg.log 2>&1
echo RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_dbg.log
echo === exec file === >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_dbg.log
type D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\exec_dbg2.txt >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_dbg.log 2>&1
