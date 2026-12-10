@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set SRC=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gsrc\gap-4.16.1\pkg\orb\src\orb.c
set OUT=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\pkg\orb\bin\x86_64-pc-cygwin-default64-kv11
if not exist "%OUT%" mkdir "%OUT%"
if exist "%OUT%\orb.so" if not exist "%OUT%\orb.so.cygwin.bak" copy /Y "%OUT%\orb.so" "%OUT%\orb.so.cygwin.bak" >nul
cd /d "%W%"
"%GMP%\bin\clang-cl.exe" /LD /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\src" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" "%SRC%" /link /OUT:"%OUT%\orb.so" /EXPORT:Init__Dynamic "%W%\libgap.lib" "%GMP%\lib\gmp.lib" "%GMP%\lib\zlib.lib" user32.lib advapi32.lib kernel32.lib > "%W%\logs_full\orb_build.log" 2>&1
echo ORB_RC=%ERRORLEVEL% >> "%W%\logs_full\orb_build.log"
dir "%OUT%\orb.so" >> "%W%\logs_full\orb_build.log" 2>&1
