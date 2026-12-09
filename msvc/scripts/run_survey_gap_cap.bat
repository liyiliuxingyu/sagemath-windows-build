@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\singular-port
python survey_gap_cap.py > survey_gap_cap.log 2>&1
type survey_gap_cap.log