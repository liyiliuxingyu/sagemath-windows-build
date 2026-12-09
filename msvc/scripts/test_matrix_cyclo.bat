@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
python -c "import sage.matrix.matrix_cyclo_dense" > D:\sn\singular-port\matrix_cyclo_import.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\matrix_cyclo_import.log
