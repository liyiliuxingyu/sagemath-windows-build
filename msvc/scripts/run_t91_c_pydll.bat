@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
"%CONDA_PREFIX%\python.exe" -X faulthandler -u D:\sn\singular-port\t91_c_pydll_run.py > D:\sn\singular-port\t91_c_pydll_run.log 2>&1
echo RUN_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_c_pydll_run.log
type D:\sn\singular-port\t91_c_pydll_run.log