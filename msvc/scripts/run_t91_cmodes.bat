@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === mode=none ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_c_mode.py none > D:\sn\singular-port\t91_c_mode_none.log 2>&1
echo RC=none %ERRORLEVEL% >> D:\sn\singular-port\t91_c_mode_none.log
echo === mode=cysignals ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_c_mode.py cysignals > D:\sn\singular-port\t91_c_mode_cysignals.log 2>&1
echo RC=cysignals %ERRORLEVEL% >> D:\sn\singular-port\t91_c_mode_cysignals.log
echo === mode=sagestruct ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_c_mode.py sagestruct > D:\sn\singular-port\t91_c_mode_sagestruct.log 2>&1
echo RC=sagestruct %ERRORLEVEL% >> D:\sn\singular-port\t91_c_mode_sagestruct.log
echo === mode=sageall ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_c_mode.py sageall > D:\sn\singular-port\t91_c_mode_sageall.log 2>&1
echo RC=sageall %ERRORLEVEL% >> D:\sn\singular-port\t91_c_mode_sageall.log