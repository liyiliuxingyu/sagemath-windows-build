@echo off
set "ENV=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
set "OLD=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\m4ri-old\pkg\Library"
@REM backup original new m4ri pieces (once)
if not exist "%ENV%\Library\bin\m4ri-2.dll.newbak" copy /Y "%ENV%\Library\bin\m4ri-2.dll" "%ENV%\Library\bin\m4ri-2.dll.newbak" >nul
if not exist "%ENV%\Library\lib\m4ri.lib.newbak" copy /Y "%ENV%\Library\lib\m4ri.lib" "%ENV%\Library\lib\m4ri.lib.newbak" >nul
if not exist "%ENV%\Library\include\m4ri.newbak" xcopy /E /I /Y "%ENV%\Library\include\m4ri" "%ENV%\Library\include\m4ri.newbak" >nul
@REM install old library
copy /Y "%OLD%\bin\m4ri-0-0-20200125.dll" "%ENV%\Library\bin\m4ri-0-0-20200125.dll" >nul
copy /Y "%OLD%\lib\m4ri.lib" "%ENV%\Library\lib\m4ri.lib" >nul
xcopy /E /I /Y "%OLD%\include\m4ri" "%ENV%\Library\include\m4ri" >nul
echo SWAP_RC=%ERRORLEVEL%
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
ninja -C build/cp312 -n > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\m4ri_ninja_dry.log 2>&1
echo DRY=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\m4ri_ninja_dry.log
