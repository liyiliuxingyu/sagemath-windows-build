@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\test_modn_double.py > D:\sn\singular-port\test_modn_double.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_modn_double.log
type D:\sn\singular-port\test_modn_double.log