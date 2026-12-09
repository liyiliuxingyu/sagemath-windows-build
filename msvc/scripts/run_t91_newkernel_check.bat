@echo off
(powershell -NoProfile -Command "(Get-FileHash D:\sn\winports\gap-msvc\libgap.dll -Algorithm SHA256).Hash.Substring(0,16)") > D:\sn\singular-port\t91_newdll_hash.log 2>&1
powershell -NoProfile -Command "Get-Item D:\sn\winports\gap-msvc\libgap.lib | ForEach-Object { $_.LastWriteTime.ToString('HH:mm:ss') }" >> D:\sn\singular-port\t91_newdll_hash.log 2>&1
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\singular-port
"%CONDA_PREFIX%\python.exe" -X faulthandler -u smoke_native_libgap.py > D:\sn\singular-port\t91_smoke_newkernel.log 2>&1
echo SMOKE_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_smoke_newkernel.log
type D:\sn\singular-port\t91_newdll_hash.log
type D:\sn\singular-port\t91_smoke_newkernel.log