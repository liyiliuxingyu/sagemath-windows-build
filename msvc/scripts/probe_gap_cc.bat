@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe
set FLAGS=/nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS -Wno-everything /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include"
if not exist "%W%\cclogs" mkdir "%W%\cclogs"
del /q "%W%\cclogs\*.log" 2>nul
for %%f in ("%W%\src\*.cc") do call :one "%%~nf"
exit /b 0
:one
set NAME=%~1
"%CC%" %FLAGS% /Fo"%W%\obj\%NAME%.cc.obj" "%W%\src\%NAME%.cc" > "%W%\cclogs\%NAME%.log" 2>&1
if errorlevel 1 (echo "%NAME% FAIL" >> "%W%\cclogs\summary.txt") else (echo "%NAME% OK" >> "%W%\cclogs\summary.txt")
exit /b 0
