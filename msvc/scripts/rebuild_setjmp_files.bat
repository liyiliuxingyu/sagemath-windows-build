@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe
for %%f in (error.c funcs.c gap.c gasman.c intrprtr.c io.c profile.c read.c serialize.c stats.c streams.c thread.c threadapi.c tracing.c trycatch.c) do call :onec %%~nf
cl /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\libgap-api.cl.obj" "%W%\src\libgap-api.c" >> "%W%\logs_full\setjmp_rebuild.log" 2>&1
echo libgapapi_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_rebuild.log"
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_attempt3.bat" >> "%W%\logs_full\setjmp_rebuild.log" 2>&1
echo liblink_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_rebuild.log"
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_exe.bat" >> "%W%\logs_full\setjmp_rebuild.log" 2>&1
echo exelink_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_rebuild.log"
exit /b 0
:onec
set NAME=%~1
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\%NAME%.clang.obj" "%W%\src\%NAME%.c" >> "%W%\logs_full\setjmp_rebuild.log" 2>&1
echo %NAME%_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_rebuild.log"
exit /b 0
