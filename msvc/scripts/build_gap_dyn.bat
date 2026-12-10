@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
set GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library
set CC=%GMP%\bin\clang-cl.exe
cd /d "%W%"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\modules.clang.obj" "%W%\src\modules.c" > "%W%\logs_full\modules_dyn.log" 2>&1
echo MODCOMP=%ERRORLEVEL% >> "%W%\logs_full\modules_dyn.log"
if errorlevel 1 goto :done
call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_attempt3.bat >> "%W%\logs_full\modules_dyn.log" 2>&1
echo LIBLINK=%ERRORLEVEL% >> "%W%\logs_full\modules_dyn.log"
call D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_exe.bat >> "%W%\logs_full\modules_dyn.log" 2>&1
echo EXELINK=%ERRORLEVEL% >> "%W%\logs_full\modules_dyn.log"
if not exist "%W%\libgap.dll" goto :done
if not exist "%W%\gap.exe" goto :done
:done
