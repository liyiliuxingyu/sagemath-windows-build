@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
del /q "D:\sn\singular-port\t91_invalidparam_trace.log" 2>nul
set OK=0
set FAIL=0
for /L %%i in (1,1,15) do call :one %%i
echo TRACE RESULT OK=%OK% FAIL=%FAIL%
echo === trace log ===
type "D:\sn\singular-port\t91_invalidparam_trace.log"
goto :eof
:one
"%CONDA_PREFIX%\python.exe" -u D:\sn\singular-port\t91_invalidparam_trace.py >nul 2>&1
if %ERRORLEVEL%==0 (set /a OK+=1) else (set /a FAIL+=1)
exit /b 0