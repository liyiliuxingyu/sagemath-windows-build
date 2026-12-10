@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe
set FLAGS=/nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\src" /I "%W%\build" /I "%GMP%\include"
if not exist "%W%\clanglogs2" mkdir "%W%\clanglogs2"
del /q "%W%\clanglogs2\summary.txt" 2>nul
for %%f in (shims gaptime iostream modules profile saveload streams sysfiles sysmem system libgap-api macfloat trycatch) do call :one %%f
exit /b 0
:one
set NAME=%~1
"%CC%" %FLAGS% /Fo"%W%\obj\%NAME%.clang.obj" "%W%\src\%NAME%.c" > "%W%\clanglogs2\%NAME%.log" 2>&1
if errorlevel 1 (echo "%NAME% FAIL" >> "%W%\clanglogs2\summary.txt") else (echo "%NAME% OK" >> "%W%\clanglogs2\summary.txt")
exit /b 0
