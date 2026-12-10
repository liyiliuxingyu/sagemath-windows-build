@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set G=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1
set OUT=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
if not exist "%OUT%" mkdir "%OUT%"
if not exist "%OUT%\obj" mkdir "%OUT%\obj"
cl /nologo /c /MD /O2 /W0 /I "%G%\src" /I "%G%\build" /Fo"%OUT%\obj\libgap-api.obj" "%G%\src\libgap-api.c" > "%OUT%\probe_libgap-api.log" 2>&1
echo RC=%ERRORLEVEL% >> "%OUT%\probe_libgap-api.log"
