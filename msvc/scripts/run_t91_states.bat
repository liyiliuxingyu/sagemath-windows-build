@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === mode=none ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_state_test.py none > D:\sn\singular-port\t91_state_none.log 2>&1
echo RC=none %ERRORLEVEL% >> D:\sn\singular-port\t91_state_none.log
echo === mode=element ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_state_test.py element > D:\sn\singular-port\t91_state_element.log 2>&1
echo RC=element %ERRORLEVEL% >> D:\sn\singular-port\t91_state_element.log
echo === mode=util ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_state_test.py util > D:\sn\singular-port\t91_state_util.log 2>&1
echo RC=util %ERRORLEVEL% >> D:\sn\singular-port\t91_state_util.log