@echo off
set "W=D:\sn\winports\gap-msvc"
set "G=D:\sn\sage-10.10\build\cp312\src\sage\libs\gap"
set "R=D:\sn\winports\gap\runtime\opt\gap-4.16.1"
copy /Y "%W%\libgap.dll" "%W%\libgap.dll.preT91" >nul
copy /Y "%G%\libgap.dll" "%G%\libgap.dll.preT91" >nul
copy /Y "%R%\libgap.dll" "%R%\libgap.dll.preT91" >nul
echo backups done
call "D:\sn\singular-port\rebuild_libgap_api.bat" > D:\sn\singular-port\t91_rebuild_libgap.log 2>&1
echo REBUILD_RC=%ERRORLEVEL% >> D:\sn\singular-port\t91_rebuild_libgap.log
if exist "%W%\libgap.dll" (echo DLL_PRESENT >> D:\sn\singular-port\t91_rebuild_libgap.log) else (echo DLL_MISSING >> D:\sn\singular-port\t91_rebuild_libgap.log)
findstr /C:"LINK_RC" /C:"API_RC" "%W%\logs_full\libgap_api4.log" >> D:\sn\singular-port\t91_rebuild_libgap.log 2>&1
type D:\sn\singular-port\t91_rebuild_libgap.log | findstr /C:"REBUILD_RC" /C:"DLL_" /C:"LINK_RC" /C:"API_RC"