@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
set "SAGE_GAP_COMMAND=D:/sn/winports/gap-msvc/gap.exe -l D:/sn/winports/gap/runtime/opt/gap-4.16.1"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
sage -t src/sage/libs/gap/libgap.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_libgap2.log 2>&1
echo LIBGAP2_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\doctest_libgap2.log
