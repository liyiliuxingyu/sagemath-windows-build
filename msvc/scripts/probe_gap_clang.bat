@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe
if not exist "%W%\logs" mkdir "%W%\logs"
for %%f in (c_oper1 c_type1 syntaxtree intfuncs) do call :one %%f
exit /b 0
:one
set NAME=%~1
"%CC%" /nologo /c /MD /O2 /W0 /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\src" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\%NAME%.clang.obj" "%W%\src\%NAME%.c" > "%W%\logs\%NAME%.clang.log" 2>&1
if errorlevel 1 (echo "%NAME% CLANG-FAIL" >> "%W%\logs\clang_summary.txt") else (echo "%NAME% CLANG-OK" >> "%W%\logs\clang_summary.txt")
exit /b 0
