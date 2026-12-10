@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe
del /q "%W%\logs_full\rebuild_clean.txt" 2>nul
for %%f in (plist error funcs gap) do call :onec %%f
call :onecc opers
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\main.clang.obj" "%W%\src\main.c" >> "%W%\logs_full\rebuild_clean.txt" 2>&1
echo main_rc=%ERRORLEVEL% >> "%W%\logs_full\rebuild_clean.txt"
cl /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\libgap-api.cl.obj" "%W%\src\libgap-api.c" >> "%W%\logs_full\rebuild_clean.txt" 2>&1
echo libgapapi_rc=%ERRORLEVEL% >> "%W%\logs_full\rebuild_clean.txt"
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_attempt3.bat" >> "%W%\logs_full\rebuild_clean.txt" 2>&1
echo libgap_link_rc=%ERRORLEVEL% >> "%W%\logs_full\rebuild_clean.txt"
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_exe.bat" >> "%W%\logs_full\rebuild_clean.txt" 2>&1
echo gap_exe_link_rc=%ERRORLEVEL% >> "%W%\logs_full\rebuild_clean.txt"
exit /b 0
:onec
set NAME=%~1
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\%NAME%.clang.obj" "%W%\src\%NAME%.c" >> "%W%\logs_full\rebuild_clean.txt" 2>&1
echo %NAME%_rc=%ERRORLEVEL% >> "%W%\logs_full\rebuild_clean.txt"
exit /b 0
:onecc
set NAME=%~1
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\%NAME%.cc.obj" "%W%\src\%NAME%.cc" >> "%W%\logs_full\rebuild_clean.txt" 2>&1
echo %NAME%cc_rc=%ERRORLEVEL% >> "%W%\logs_full\rebuild_clean.txt"
exit /b 0
