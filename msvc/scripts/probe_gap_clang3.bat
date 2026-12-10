@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe
set FLAGS=/nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\src" /I "%W%\build" /I "%GMP%\include"
if not exist "%W%\clanglogs3" mkdir "%W%\clanglogs3"
del /q "%W%\clanglogs3\*.log" 2>nul
del /q "%W%\clanglogs3\summary.txt" 2>nul
for %%f in (shims gaptime iostream modules profile saveload streams sysfiles sysmem system macfloat trycatch) do call :one %%f
cl /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\src" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\libgap-api.cl.obj" "%W%\src\libgap-api.c" > "%W%\clanglogs3\libgap-api.cl.log" 2>&1
if errorlevel 1 (echo "libgap-api(cl) FAIL" >> "%W%\clanglogs3\summary.txt") else (echo "libgap-api(cl) OK" >> "%W%\clanglogs3\summary.txt")
exit /b 0
:one
set NAME=%~1
"%CC%" %FLAGS% /Fo"%W%\obj\%NAME%.clang.obj" "%W%\src\%NAME%.c" > "%W%\clanglogs3\%NAME%.log" 2>&1
if errorlevel 1 (echo "%NAME% FAIL" >> "%W%\clanglogs3\summary.txt") else (echo "%NAME% OK" >> "%W%\clanglogs3\summary.txt")
exit /b 0
