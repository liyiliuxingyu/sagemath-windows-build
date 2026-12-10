@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
cd /d "%W%"
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_attempt3.bat" > libgap_relink2.log 2>&1
echo LIB_RC=%ERRORLEVEL% >> libgap_relink2.log
cl /nologo /MD /O2 /w harness.c "%W%\libgap.lib" "%GMP%\lib\gmp.lib" "%GMP%\lib\zlib.lib" ws2_32.lib user32.lib advapi32.lib /link /SUBSYSTEM:CONSOLE /STACK:67108864 /OUT:harness.exe > harness_build.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> harness_build.log
del /q harness3.log 2>nul
harness.exe > harness3.log 2>&1
echo HARNESS_RC=%ERRORLEVEL% >> harness3.log
