@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10\src
if not exist D:\sn\winports\linbox-modules mkdir D:\sn\winports\linbox-modules
"%CONDA_PREFIX%\Scripts\cython.exe" -3 --cplus -I . -o D:\sn\winports\linbox-modules\matrix_modn_dense_double.cpp sage\matrix\matrix_modn_dense_double.pyx > D:\sn\singular-port\cython_modn_double.log 2>&1
echo CYTHON_RC=%ERRORLEVEL% >> D:\sn\singular-port\cython_modn_double.log
type D:\sn\singular-port\cython_modn_double.log