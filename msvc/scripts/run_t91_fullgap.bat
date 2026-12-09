@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=%GMP%\bin\clang-cl.exe
set FLAGS=/nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include"
set LOG=%W%\logs_full\full_rebuild.txt
del /q "%LOG%" 2>nul
echo === compiling all GAP sources ===
for %%F in ("%W%\src\*.c") do call :one "%%~nF"
for %%F in ("%W%\src\*.cc") do call :onecc "%%~nF"
echo === compiling libgap-api with cl ===
cl /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\libgap-api.cl.obj" "%W%\src\libgap-api.c" >> "%LOG%" 2>&1
echo libgapapi_rc=%ERRORLEVEL% >> "%LOG%"
echo === linking libgap.dll and gap.exe ===
call "D:\sn\singular-port\gap_link_attempt3.bat" >> "%LOG%" 2>&1
echo libgap_link_rc=%ERRORLEVEL% >> "%LOG%"
call "D:\sn\singular-port\gap_link_exe.bat" >> "%LOG%" 2>&1
echo gap_exe_link_rc=%ERRORLEVEL% >> "%LOG%"
exit /b 0
:one
set NAME=%~1
if /I "%NAME%"=="main" exit /b 0
if /I "%NAME%"=="boehm_gc" exit /b 0
if /I "%NAME%"=="julia_gc" exit /b 0
if /I "%NAME%"=="compstat_empty" exit /b 0
if /I "%NAME%"=="libgap-api" exit /b 0
"%CC%" %FLAGS% /Fo"%W%\obj\%NAME%.clang.obj" "%W%\src\%NAME%.c" >> "%LOG%" 2>&1
echo %NAME%_rc=%ERRORLEVEL% >> "%LOG%"
exit /b 0
:onecc
set NAME=%~1
"%CC%" %FLAGS% /Fo"%W%\obj\%NAME%.cc.obj" "%W%\src\%NAME%.cc" >> "%LOG%" 2>&1
echo %NAME%_rc=%ERRORLEVEL% >> "%LOG%"
exit /b 0