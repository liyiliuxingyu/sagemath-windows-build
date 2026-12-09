@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\main.clang.obj" "%W%\src\main.c" > "%W%\logs_full\main2.log" 2>&1
echo MAIN_RC=%ERRORLEVEL% >> "%W%\logs_full\main2.log"
call "D:\sn\singular-port\gap_link_exe.bat" >> "%W%\logs_full\main2.log" 2>&1
echo LINK_RC=%ERRORLEVEL% >> "%W%\logs_full\main2.log"
cd /d "%W%"
set GAP_USE_LIBGAP_API=1
gap.exe > gap_api_mode.log 2>&1
echo RC=%ERRORLEVEL% >> gap_api_mode.log
