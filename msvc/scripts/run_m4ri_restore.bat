@echo off
set "ENV=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
@REM restore new m4ri pieces
copy /Y "%ENV%\Library\bin\m4ri-2.dll.newbak" "%ENV%\Library\bin\m4ri-2.dll" >nul
copy /Y "%ENV%\Library\lib\m4ri.lib.newbak" "%ENV%\Library\lib\m4ri.lib" >nul
if exist "%ENV%\Library\include\m4ri.newbak" (
  rmdir /S /Q "%ENV%\Library\include\m4ri" 2>nul
  move "%ENV%\Library\include\m4ri.newbak" "%ENV%\Library\include\m4ri" >nul
)
echo RESTORE_DONE
powershell -NoProfile -Command "Get-ChildItem '%ENV%\Library\include\m4ri\*' | ForEach-Object { $_.LastWriteTime = Get-Date }; (Get-Item '%ENV%\Library\lib\m4ri.lib').LastWriteTime = Get-Date; (Get-Item '%ENV%\Library\bin\m4ri-2.dll').LastWriteTime = Get-Date" >nul 2>&1
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
ninja -C build/cp312 > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\m4ri_rebuild_new.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\m4ri_rebuild_new.log
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
python -X faulthandler -u D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_m4ri.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_m4ri3.log 2>&1
echo TEST=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t71_m4ri3.log
