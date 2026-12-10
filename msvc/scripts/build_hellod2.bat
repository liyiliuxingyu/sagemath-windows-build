@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set SRC=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gsrc\gap-4.16.1\pkg\example\src\hellod.c
cd /d "%W%"
"%GMP%\bin\clang-cl.exe" /LD /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\src" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" "%SRC%" /link /OUT:"%W%\hellod.dll" /EXPORT:Init__Dynamic "%W%\libgap.lib" "%GMP%\lib\gmp.lib" "%GMP%\lib\zlib.lib" user32.lib advapi32.lib kernel32.lib > "%W%\logs_full\hellod_build2.log" 2>&1
echo HELLO2_RC=%ERRORLEVEL% >> "%W%\logs_full\hellod_build2.log"
dir "%W%\hellod.dll" >> "%W%\logs_full\hellod_build2.log" 2>&1
