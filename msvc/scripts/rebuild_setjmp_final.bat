@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe
del "%W%\logs_full\setjmp_final.log" 2>nul
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\error.clang.obj" "%W%\src\error.c" >> "%W%\logs_full\setjmp_final.log" 2>&1
echo error_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_final.log"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\trycatch.clang.obj" "%W%\src\trycatch.c" >> "%W%\logs_full\setjmp_final.log" 2>&1
echo trycatch_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_final.log"
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_attempt3.bat" >> "%W%\logs_full\setjmp_final.log" 2>&1
echo liblink_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_final.log"
