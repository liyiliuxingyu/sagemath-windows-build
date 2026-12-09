@echo off
set ROOT=D:\sn\portable-test
set SAGE_PORTABLE_BUNDLE_ROOT=%ROOT%
set SAGE_PORTABLE_PORTS_ROOT=%ROOT%\singular-port
set SAGE_PORTABLE_SAGE_ROOT=D:\sn\sage-10.10
set SAGE_PORTABLE_ENV_ROOT=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev
set SAGE_PORTABLE_WINPORTS_ROOT=D:\sn\winports
set SAGE_PORTABLE_DATA_ROOT=D:\sn\winports\sage-data
set SAGE_PORTABLE_WINPORTS_FWD=D:/sn/winports
echo === manual activation ===
call %ROOT%\singular-port\env_sage_dev.portable.bat
echo ACT_RC=%ERRORLEVEL%
echo CONDA_PREFIX=%CONDA_PREFIX%
"%CONDA_PREFIX%\python.exe" -c "print(2+2)"
echo PY_RC=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -m sage.cli --version
echo SAGECLI_RC=%ERRORLEVEL%
echo === activation with noop vcvars ===
set SAGE_PORT_VCVARS=D:\sn\singular-port\t90_noop_vcvars.bat
call %ROOT%\singular-port\env_sage_dev.portable.bat
echo ACT2_RC=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -m sage.cli --version
echo SAGECLI2_RC=%ERRORLEVEL%
