@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "ENV=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
powershell -NoProfile -Command "Get-ChildItem '%ENV%\Library\include\m4ri\*' | ForEach-Object { $_.LastWriteTime = Get-Date }; (Get-Item '%ENV%\Library\lib\m4ri.lib').LastWriteTime = Get-Date; (Get-Item '%ENV%\Library\bin\m4ri-0-0-20200125.dll').LastWriteTime = Get-Date" >nul 2>&1
cd /d D:\sn\sage-10.10
ninja -C build/cp312 -n > D:\sn\singular-port\m4ri_ninja_dry2.log 2>&1
echo DRY2=%ERRORLEVEL% >> D:\sn\singular-port\m4ri_ninja_dry2.log
