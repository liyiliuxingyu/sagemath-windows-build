@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
python t88_fix_ffb.py > D:\sn\singular-port\t88_fix_ffb.log 2>&1
echo FIX=%ERRORLEVEL% >> D:\sn\singular-port\t88_fix_ffb.log
python make_classification.py >> D:\sn\singular-port\t88_fix_ffb.log 2>&1
echo CLS=%ERRORLEVEL% >> D:\sn\singular-port\t88_fix_ffb.log
python regen_t18_report.py >> D:\sn\singular-port\t88_fix_ffb.log 2>&1
echo T18=%ERRORLEVEL% >> D:\sn\singular-port\t88_fix_ffb.log
