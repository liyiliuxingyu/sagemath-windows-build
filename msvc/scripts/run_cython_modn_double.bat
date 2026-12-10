@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src
if not exist D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-modules mkdir D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-modules
"%CONDA_PREFIX%\Scripts\cython.exe" -3 --cplus -I . -o D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-modules\matrix_modn_dense_double.cpp sage\matrix\matrix_modn_dense_double.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cython_modn_double.log 2>&1
echo CYTHON_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cython_modn_double.log
type D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\cython_modn_double.log