@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\plist.clang.obj" "%W%\src\plist.c" > "%W%\logs_full\plist.log" 2>&1
echo PLIST_RC=%ERRORLEVEL% >> "%W%\logs_full\plist.log"
cd /d "%W%"
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_exe.bat" >nul 2>&1
echo EXE_RELINK=%ERRORLEVEL% >> "%W%\logs_full\plist.log"
