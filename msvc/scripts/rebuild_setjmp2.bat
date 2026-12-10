@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe
del "%W%\logs_full\setjmp_fix2.log" 2>nul
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\error.clang.obj" "%W%\src\error.c" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo error_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\funcs.clang.obj" "%W%\src\funcs.c" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo funcs_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\gap.clang.obj" "%W%\src\gap.c" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo gap_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\gasman.clang.obj" "%W%\src\gasman.c" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo gasman_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\intrprtr.clang.obj" "%W%\src\intrprtr.c" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo intrprtr_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\io.clang.obj" "%W%\src\io.c" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo io_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\profile.clang.obj" "%W%\src\profile.c" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo profile_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\read.clang.obj" "%W%\src\read.c" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo read_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\stats.clang.obj" "%W%\src\stats.c" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo stats_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\streams.clang.obj" "%W%\src\streams.c" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo streams_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\tracing.clang.obj" "%W%\src\tracing.c" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo tracing_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\trycatch.clang.obj" "%W%\src\trycatch.c" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo trycatch_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
cl /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\libgap-api.cl.obj" "%W%\src\libgap-api.c" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo libgapapi_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_attempt3.bat" >> "%W%\logs_full\setjmp_fix2.log" 2>&1
echo liblink_rc=%ERRORLEVEL% >> "%W%\logs_full\setjmp_fix2.log"
