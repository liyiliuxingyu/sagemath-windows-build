@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
"%CONDA_PREFIX%\python.exe" -u D:\sn\singular-port\test_matrix_classes.py > D:\sn\singular-port\test_matrix_classes.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_matrix_classes.log