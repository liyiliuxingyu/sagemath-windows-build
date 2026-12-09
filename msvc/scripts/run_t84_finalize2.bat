@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
python make_classification.py > D:\sn\singular-port\t84_classify2.log 2>&1
echo CLS=%ERRORLEVEL% >> D:\sn\singular-port\t84_classify2.log
python regen_t18_report.py >> D:\sn\singular-port\t84_classify2.log 2>&1
echo T18=%ERRORLEVEL% >> D:\sn\singular-port\t84_classify2.log
cmd /c run_capability2.bat > D:\sn\singular-port\t84_capability2.log 2>&1
echo CAP=%ERRORLEVEL% >> D:\sn\singular-port\t84_classify2.log
