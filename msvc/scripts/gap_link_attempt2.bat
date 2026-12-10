@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
cd /d "%W%"
set OBJS=
for %%f in ("%W%\src\*.c") do call :addobj "%%~nf"
goto :link
:addobj
set NAME=%~1
if /I "%NAME%"=="main" exit /b 0
if /I "%NAME%"=="boehm_gc" exit /b 0
if /I "%NAME%"=="julia_gc" exit /b 0
if /I "%NAME%"=="compstat_empty" exit /b 0
if /I "%NAME%"=="libgap-api" (set OBJS=%OBJS% obj\libgap-api.cl.obj & exit /b 0)
set OBJS=%OBJS% obj\%NAME%.clang.obj
exit /b 0
:link
set OBJS=%OBJS% obj\version.clang.obj
link /nologo /DLL /MACHINE:X64 /OUT:"%W%\libgap.dll" /IMPLIB:"%W%\libgap.lib" /DEF:"%W%\gap_native.def" %OBJS% "%GMP%\lib\gmp.lib" ws2_32.lib user32.lib advapi32.lib kernel32.lib > "%W%\link2.log" 2>&1
echo LINK_RC=%ERRORLEVEL% >> "%W%\link2.log"
