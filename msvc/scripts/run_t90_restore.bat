@echo off
set "G=D:\sn\sage-10.10\build\cp312\src\sage\libs\gap"
set "W=D:\sn\winports\gap-msvc"
set "R=D:\sn\winports\gap\runtime\opt\gap-4.16.1"
if exist "%G%\libgap.dll.relink" copy /Y "%G%\libgap.dll.relink" "%G%\libgap.dll" >nul
if exist "%W%\libgap.dll.relink" copy /Y "%W%\libgap.dll.relink" "%W%\libgap.dll" >nul
if exist "%G%\libgap.dll.relink" copy /Y "%G%\libgap.dll.relink" "%R%\libgap.dll" >nul
del /Q "%G%\libgap.dll.relink" "%W%\libgap.dll.relink" 2>nul
set "D=D:\sn\winports\gap\runtime\opt\gap-4.16.1\pkg\gauss\bin\x86_64-pc-cygwin-default64-kv11"
if exist "%D%\gauss.so.off" del /Q "%D%\gauss.so.off"
if exist "%D%\gauss.so.msvc.off" move /Y "%D%\gauss.so.msvc.off" "%D%\gauss.so.msvc" >nul
if exist "%D%\gauss.so" move /Y "%D%\gauss.so" "%D%\gauss.so.msvc" >nul 2>nul
dir /b "%D%"
echo RESTORE_DONE
