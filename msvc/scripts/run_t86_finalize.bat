@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
python make_classification.py > D:\sn\singular-port\t86_classify.log 2>&1
echo CLS=%ERRORLEVEL% >> D:\sn\singular-port\t86_classify.log
python regen_t18_report.py >> D:\sn\singular-port\t86_classify.log 2>&1
echo T18=%ERRORLEVEL% >> D:\sn\singular-port\t86_classify.log
cmd /c run_ci.bat --with-check-final >> D:\sn\singular-port\t86_ci.log 2>&1
echo CI=%ERRORLEVEL% >> D:\sn\singular-port\t86_ci.log
