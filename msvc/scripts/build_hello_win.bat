@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
cd /d "%W%"
"%GMP%\bin\clang-cl.exe" /LD /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\src" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" "%W%\hello_win.c" /link /OUT:"%W%\hello_win.dll" /EXPORT:Init__Dynamic "%W%\libgap.lib" "%GMP%\lib\gmp.lib" "%GMP%\lib\zlib.lib" user32.lib advapi32.lib kernel32.lib > "%W%\logs_full\hello_win_build.log" 2>&1
echo HW_RC=%ERRORLEVEL% >> "%W%\logs_full\hello_win_build.log"
dir "%W%\hello_win.dll" >> "%W%\logs_full\hello_win_build.log" 2>&1
