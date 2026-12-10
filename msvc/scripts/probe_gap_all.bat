@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
if not exist "%W%\logs" mkdir "%W%\logs"
del /q "%W%\logs\*.log" 2>nul
del /q "%W%\logs\summary.txt" 2>nul
for %%f in ("%W%\src\*.c") do call :one "%%~nf"
echo DONE >> "%W%\logs\summary.txt"
exit /b 0
:one
set NAME=%~1
cl /nologo /c /MD /O2 /W0 /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\src" /I "%W%\build" /Fo"%W%\obj\%NAME%.obj" "%W%\src\%NAME%.c" > "%W%\logs\%NAME%.log" 2>&1
if errorlevel 1 (echo "%NAME% FAIL" >> "%W%\logs\summary.txt") else (echo "%NAME% OK" >> "%W%\logs\summary.txt")
exit /b 0
