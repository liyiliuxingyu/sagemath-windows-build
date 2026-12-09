@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\singular-port
python t87_finalize.py > D:\sn\singular-port\t87_finalize.log 2>&1
echo FIN=%ERRORLEVEL% >> D:\sn\singular-port\t87_finalize.log
python make_classification.py >> D:\sn\singular-port\t87_finalize.log 2>&1
echo CLS=%ERRORLEVEL% >> D:\sn\singular-port\t87_finalize.log
python regen_t18_report.py >> D:\sn\singular-port\t87_finalize.log 2>&1
echo T18=%ERRORLEVEL% >> D:\sn\singular-port\t87_finalize.log
cmd /c run_ci.bat --with-check-final >> D:\sn\singular-port\t87_ci.log 2>&1
echo CI=%ERRORLEVEL% >> D:\sn\singular-port\t87_ci.log
