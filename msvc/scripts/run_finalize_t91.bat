@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python finalize_t91.py > finalize_t91.log 2>&1
echo FIN_RC=%ERRORLEVEL% >> finalize_t91.log
type finalize_t91.log