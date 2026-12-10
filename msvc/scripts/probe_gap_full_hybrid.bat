@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe
set FLAGS=/nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include"
if not exist "%W%\logs_full" mkdir "%W%\logs_full"
del /q "%W%\logs_full\*.log" 2>nul
del /q "%W%\logs_full\summary.txt" 2>nul
for %%f in ("%W%\src\*.c") do call :one "%%~nf"
echo DONE >> "%W%\logs_full\summary.txt"
exit /b 0
:one
set NAME=%~1
if /I "%NAME%"=="main" (echo "%NAME% SKIP" >> "%W%\logs_full\summary.txt" & exit /b 0)
if /I "%NAME%"=="boehm_gc" (echo "%NAME% SKIP" >> "%W%\logs_full\summary.txt" & exit /b 0)
if /I "%NAME%"=="julia_gc" (echo "%NAME% SKIP" >> "%W%\logs_full\summary.txt" & exit /b 0)
if /I "%NAME%"=="libgap-api" (cl /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\%NAME%.cl.obj" "%W%\src\%NAME%.c" > "%W%\logs_full\%NAME%.log" 2>&1 & (if errorlevel 1 (echo "%NAME% FAIL" >> "%W%\logs_full\summary.txt") else (echo "%NAME% OK" >> "%W%\logs_full\summary.txt")) & exit /b 0)
"%CC%" %FLAGS% /Fo"%W%\obj\%NAME%.clang.obj" "%W%\src\%NAME%.c" > "%W%\logs_full\%NAME%.log" 2>&1
if errorlevel 1 (echo "%NAME% FAIL" >> "%W%\logs_full\summary.txt") else (echo "%NAME% OK" >> "%W%\logs_full\summary.txt")
exit /b 0
