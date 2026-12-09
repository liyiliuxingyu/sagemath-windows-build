@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
del /q "build\cp312\src\sage\libs\gap\util.cp312-win_amd64.pyd.p\*.obj" 2>nul
ninja -C build/cp312 "src/sage/libs/gap/util.cp312-win_amd64.pyd" > D:\sn\singular-port\t91_ipfix_build.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t91_ipfix_build.log
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
set OK=0
set FAIL=0
for /L %%i in (1,1,10) do call :one %%i
echo IPFIX RESULT OK=%OK% FAIL=%FAIL%
goto :eof
:one
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; g.libgap.eval('1+1')" >nul 2>&1
if %ERRORLEVEL%==0 (set /a OK+=1) else (set /a FAIL+=1)
exit /b 0