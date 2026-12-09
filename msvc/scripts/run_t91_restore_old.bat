@echo off
set "W=D:\sn\winports\gap-msvc"
set "G=D:\sn\sage-10.10\build\cp312\src\sage\libs\gap"
set "R=D:\sn\winports\gap\runtime\opt\gap-4.16.1"
echo === restoring pre-rebuild kernel (AFE9) ===
if exist "%W%\libgap.dll.preT91" copy /Y "%W%\libgap.dll.preT91" "%W%\libgap.dll" >nul
if exist "%G%\libgap.dll.preT91" copy /Y "%G%\libgap.dll.preT91" "%G%\libgap.dll" >nul
if exist "%R%\libgap.dll.preT91" copy /Y "%R%\libgap.dll.preT91" "%R%\libgap.dll" >nul
(powershell -NoProfile -Command "(Get-FileHash \"%W%\libgap.dll\" -Algorithm SHA256).Hash.Substring(0,16)") > D:\sn\singular-port\t91_restore_hash.log 2>&1
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
set OK=0
set FAIL=0
for /L %%i in (1,1,10) do call :one %%i
echo SMOKE RESULT OK=%OK% FAIL=%FAIL%
for /L %%i in (1,1,5) do call :two %%i
echo CMIN5 RESULT OK=%OK2% FAIL=%FAIL2%
goto :eof
:one
"%CONDA_PREFIX%\python.exe" -u D:\sn\singular-port\smoke_native_libgap.py >nul 2>&1
if %ERRORLEVEL%==0 (set /a OK+=1) else (set /a FAIL+=1)
exit /b 0
:two
"%CONDA_PREFIX%\python.exe" -u D:\sn\singular-port\t91_cmin5_test.py >nul 2>&1
if %ERRORLEVEL%==0 (set /a OK2+=1) else (set /a FAIL2+=1)
exit /b 0