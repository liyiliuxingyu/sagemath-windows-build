@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
cl /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\libgap-api.cl.obj" "%W%\src\libgap-api.c" > "%W%\logs_full\libgap_api3.log" 2>&1
echo API_RC=%ERRORLEVEL% >> "%W%\logs_full\libgap_api3.log"
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_attempt3.bat" >> "%W%\logs_full\libgap_api3.log" 2>&1
echo LINK_RC=%ERRORLEVEL% >> "%W%\logs_full\libgap_api3.log"
dumpbin /nologo /exports "%W%\libgap.dll" > "%W%\exports_check.txt" 2>&1
findstr /C:"GAP_True" /C:"GAP_False" /C:"GAP_Fail" "%W%\exports_check.txt" >> "%W%\logs_full\libgap_api3.log" 2>&1
