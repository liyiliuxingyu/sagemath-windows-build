@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
python -u -c "import os; print('before', flush=True); os.abort()" > D:\sn\singular-port\t73_abortprobe.log 2>&1
echo ABORT_RC=%ERRORLEVEL% >> D:\sn\singular-port\t73_abortprobe.log
