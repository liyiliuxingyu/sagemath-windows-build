@echo off
echo === dev activation sage.cli version ===
call "D:\sn\singular-port\env_sage_dev.bat" >nul
"%CONDA_PREFIX%\python.exe" -m sage.cli --version
echo DEV_RC=%ERRORLEVEL%
set > D:\sn\singular-port\t90_env_dev.txt
echo === portable activation import sage.all ===
set ROOT=D:\sn\portable-test
set SAGE_PORTABLE_BUNDLE_ROOT=%ROOT%
set SAGE_PORTABLE_PORTS_ROOT=%ROOT%\singular-port
set SAGE_PORTABLE_SAGE_ROOT=D:\sn\sage-10.10
set SAGE_PORTABLE_ENV_ROOT=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev
set SAGE_PORTABLE_WINPORTS_ROOT=D:\sn\winports
set SAGE_PORTABLE_DATA_ROOT=D:\sn\winports\sage-data
set SAGE_PORTABLE_WINPORTS_FWD=D:/sn/winports
call %ROOT%\singular-port\env_sage_dev.portable.bat
"%CONDA_PREFIX%\python.exe" -c "import sage.all; print('sage.all OK')"
echo IMP_RC=%ERRORLEVEL%
set > D:\sn\singular-port\t90_env_portable.txt
