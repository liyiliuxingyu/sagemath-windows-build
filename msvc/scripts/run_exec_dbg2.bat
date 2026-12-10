@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
gap.exe -A -q -b -E -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" "D:/sn/singular-port/exec_dbg2.g" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\exec_dbg2_out.log 2>&1
echo GAP_SCRIPT_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\exec_dbg2_out.log
echo === OUTPUT FILE === >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\exec_dbg2_out.log
type D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\exec_dbg2.txt >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\exec_dbg2_out.log 2>&1
