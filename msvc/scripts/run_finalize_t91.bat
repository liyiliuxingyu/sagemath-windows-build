@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\singular-port
python finalize_t91.py > finalize_t91.log 2>&1
echo FIN_RC=%ERRORLEVEL% >> finalize_t91.log
type finalize_t91.log