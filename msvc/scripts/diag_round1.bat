@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /nologo /dependents "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\gp.exe" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gp_deps.txt 2>&1
echo DEPS_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gp_deps.txt
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
echo quit; > quit_input.txt
gap.exe -l "D:/sn/winports/gap/runtime/opt/gap-4.16.1" -q -b -E < quit_input.txt > gap_quit_test.log 2>&1
echo GAP_QUIT_RC=%ERRORLEVEL% >> gap_quit_test.log
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
sage -t --serial src/sage/misc/functional.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_sample_functional.log 2>&1
echo SAMPLE1_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_sample_functional.log
sage -t --serial src/sage/misc/prandom.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_sample_prandom.log 2>&1
echo SAMPLE2_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_sample_prandom.log
sage -t --serial src/sage/rings/rational_field.py > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_sample_ratfield.log 2>&1
echo SAMPLE3_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dt_sample_ratfield.log
