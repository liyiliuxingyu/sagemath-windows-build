@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
set OK=0
set FAIL=0
for /L %%i in (1,1,10) do call :one %%i
echo RELIABILITY OK=%OK% FAIL=%FAIL%
call "D:\sn\singular-port\run_t89_libgap2.bat" >nul 2>&1
echo T89_2_RC=%ERRORLEVEL%
call "D:\sn\singular-port\run_t89_libgap3.bat" >nul 2>&1
echo T89_3_RC=%ERRORLEVEL%
goto :eof
:one
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; assert str(g.libgap.eval('1+1')) == '2'" >nul 2>&1
if %ERRORLEVEL%==0 (set /a OK+=1) else (set /a FAIL+=1)
exit /b 0