@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe
cd /d "%W%"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%GMP%\include" /Fo"%W%\obj\version.clang.obj" "%W%\build\version.c" > "%W%\logs_full\version.log" 2>&1
echo VERSION_RC=%ERRORLEVEL% >> "%W%\logs_full\version.log"
dumpbin /nologo /symbols obj\*.obj > "%W%\symbols.txt" 2>&1
echo DUMPBIN=%ERRORLEVEL% >> "%W%\logs_full\version.log"
