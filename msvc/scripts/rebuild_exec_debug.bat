@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "W=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc"
set "GMP=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library"
set "CC=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\clang-cl.exe"
"%CC%" /nologo /c /MD /O2 /w /D_CRT_SECURE_NO_WARNINGS /FI"%W%\include\gap_msvc_compat.h" /I "%W%\include" /I "%W%\build" /I "%GMP%\include" /Fo"%W%\obj\iostream.clang.obj" "%W%\src\iostream.c" > "%W%\iostream_dbg.log" 2>&1
echo COMPILE_RC=%ERRORLEVEL% >> "%W%\iostream_dbg.log"
if errorlevel 1 goto :done
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_attempt3.bat" >nul 2>&1
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_exe.bat" >nul 2>&1
del "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\exec_c_debug.txt" 2>nul
cd /d "%W%"
gap.exe -A -q -b -E -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" "D:/sn/singular-port/exec_dbg2.g" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\exec_dbg2_out2.log 2>&1
echo SCRIPT_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\exec_dbg2_out2.log
:done
