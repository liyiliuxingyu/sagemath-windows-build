@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set PY=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\python.exe
cd /d "%W%"
set OBJS=
for %%f in ("%W%\src\*.c") do call :addobj "%%~nf"
for %%f in ("%W%\src\*.cc") do call :addcc "%%~nf"
set OBJS=%OBJS% obj\version.clang.obj
dumpbin /nologo /symbols %OBJS% > "%W%\symbols_exact.txt" 2>&1
"%PY%" D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gen_gap_def_exact.py > "%W%\defgen.log" 2>&1
cl /nologo /LD /MD /O2 /w %OBJS% "%GMP%\lib\gmp.lib" "%GMP%\lib\zlib.lib" ws2_32.lib user32.lib advapi32.lib kernel32.lib /link /DEF:"%W%\gap_native_exact.def" /OUT:"%W%\libgap.dll" /IMPLIB:"%W%\libgap.lib" /MAP:"%W%\libgap.map" > "%W%\link3.log" 2>&1
echo LINK_RC=%ERRORLEVEL% >> "%W%\link3.log"
exit /b 0
:addobj
set NAME=%~1
if /I "%NAME%"=="main" exit /b 0
if /I "%NAME%"=="boehm_gc" exit /b 0
if /I "%NAME%"=="julia_gc" exit /b 0
if /I "%NAME%"=="compstat_empty" exit /b 0
if /I "%NAME%"=="libgap-api" (set OBJS=%OBJS% obj\libgap-api.cl.obj & exit /b 0)
set OBJS=%OBJS% obj\%NAME%.clang.obj
exit /b 0
:addcc
set NAME=%~1
set OBJS=%OBJS% obj\%NAME%.cc.obj
exit /b 0
