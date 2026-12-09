@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\singular-port
python survey_issues.py > survey_issues.log 2>&1
type survey_issues.log