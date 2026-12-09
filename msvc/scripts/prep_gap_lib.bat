@echo off
set G=D:\sn\winports\gap\runtime\opt\gap-4.16.1
set OUT=D:\sn\winports\gap
if not exist "%OUT%\include\gap" mkdir "%OUT%\include\gap"
if not exist "%OUT%\lib" mkdir "%OUT%\lib"
copy /Y "%G%\src\*.h" "%OUT%\include\gap\" >nul
copy /Y "%G%\build\*.h" "%OUT%\include\gap\" >nul
echo headers: 
dir /b "%OUT%\include\gap\*.h" | find /c /v ""
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /nologo /exports "%G%\libgap.dll" > D:\sn\singular-port\libgap_exports.txt 2>&1
echo DUMPBIN=%ERRORLEVEL% >> D:\sn\singular-port\libgap_exports.txt
