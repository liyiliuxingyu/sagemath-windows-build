@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python survey_fail_details.py > survey_fail_details.log 2>&1
type survey_fail_details.log