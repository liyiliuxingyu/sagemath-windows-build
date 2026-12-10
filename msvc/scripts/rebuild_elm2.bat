@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe
for %%f in (plist error) do call :one %%f
cmd /c "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_exe.bat" >nul 2>&1
echo EXE_RELINK=%ERRORLEVEL% >> "%W%\logs_full\elm2.txt"
exit /b 0
:one
set NAME=%~1
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\%NAME%.clang.obj" "%W%\src\%NAME%.c" > "%W%\logs_full\%NAME%.elm2.log" 2>&1
if errorlevel 1 (echo "%NAME% FAIL" >> "%W%\logs_full\elm2.txt") else (echo "%NAME% OK" >> "%W%\logs_full\elm2.txt")
exit /b 0
