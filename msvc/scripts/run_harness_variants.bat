@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
cd /d "%W%"
cl /nologo /MD /O2 /w harness.c "%W%\libgap.lib" "%GMP%\lib\gmp.lib" "%GMP%\lib\zlib.lib" ws2_32.lib user32.lib advapi32.lib /link /SUBSYSTEM:CONSOLE /STACK:67108864 /OUT:harness.exe > harness_build.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> harness_build.log
harness.exe > harness4a.log 2>&1
echo RC_A=%ERRORLEVEL% >> harness4a.log
harness.exe chdir > harness4b.log 2>&1
echo RC_B=%ERRORLEVEL% >> harness4b.log
