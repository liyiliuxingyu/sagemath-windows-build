@echo off
echo === current libgap.dll hashes ===
powershell -NoProfile -Command "foreach ($p in @('D:\sn\winports\gap-msvc\libgap.dll','D:\sn\sage-10.10\build\cp312\src\sage\libs\gap\libgap.dll','D:\sn\winports\gap\runtime\opt\gap-4.16.1\libgap.dll')) { $h=(Get-FileHash $p -Algorithm SHA256).Hash.Substring(0,16); Write-Output ($h + ' ' + $p) }"
echo === remove unused helper pyd ===
if exist "D:\sn\sage-10.10\build\cp312\src\sage\libs\gap\_gap_native_init.pyd" del /Q "D:\sn\sage-10.10\build\cp312\src\sage\libs\gap\_gap_native_init.pyd"
echo done
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\singular-port
echo === capability matrix refresh ===
call "D:\sn\singular-port\run_capability2.bat" > D:\sn\singular-port\t91_capability.log 2>&1
echo CAP_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_capability.log
type D:\sn\singular-port\t91_capability.log | findstr /C:"present" /C:"absent" /C:"errors" /C:"CAP_RC"