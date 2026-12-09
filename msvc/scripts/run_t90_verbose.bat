@echo off
set ROOT=D:\sn\portable-test
set SAGE_PORT_VERBOSE=1
echo === VERBOSE real --version ===
call %ROOT%\singular-port\portable_sage.bat --version
echo VERBOSE_RC=%ERRORLEVEL%
echo === direct python import from portable env ===
set SAGE_PORT_VERBOSE=
call %ROOT%\singular-port\env_sage_dev.portable.bat
echo ACT_RC=%ERRORLEVEL%
echo CONDA_PREFIX=%CONDA_PREFIX%
"%CONDA_PREFIX%\python.exe" -c "print(1+1)"
echo PY_RC=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -c "import sage.all; print(sage.all.__name__)"
echo IMPORT_RC=%ERRORLEVEL%
