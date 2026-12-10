@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
set NINJA=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\ninja.EXE
%NINJA% -C build/cp312 src/sage/libs/gap/libgap.cp312-win_amd64.pyd > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_libgap_eager.log 2>&1
echo EAGER_BUILD_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\build_libgap_eager.log
if errorlevel 1 goto :done
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\libgap.dll" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\sage\libs\gap" >nul
sage -t --serial src/sage/libs/gap/element.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_element_exec3.log 2>&1
echo ELEMENT_EXEC3_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_element_exec3.log
:done
