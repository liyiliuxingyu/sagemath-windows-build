@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
cl /nologo /c /MD /O2 /W0 /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\src" /I "%W%\build" /Fo"%W%\obj\libgap-api.obj" "%W%\src\libgap-api.c" > "%W%\probe2.log" 2>&1
echo RC=%ERRORLEVEL% >> "%W%\probe2.log"
