@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
set NINJA=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\ninja.EXE
%NINJA% -C build/cp312 src/sage/rings/padics/padic_relaxed_element.cp312-win_amd64.pyd > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_padic_relaxed.log 2>&1
echo PADIC_BUILD_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_padic_relaxed.log
%NINJA% -C build/cp312 src/sage/rings/finite_rings/integer_mod.cp312-win_amd64.pyd > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_integer_mod.log 2>&1
echo INTMOD_BUILD_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_integer_mod.log
