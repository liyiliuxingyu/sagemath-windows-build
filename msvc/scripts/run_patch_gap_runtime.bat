@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python patch_gap_runtime.py > patch_gap_runtime.log 2>&1
echo PATCH_RC=%ERRORLEVEL% >> patch_gap_runtime.log
type patch_gap_runtime.log