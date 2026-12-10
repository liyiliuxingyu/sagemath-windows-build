@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
dumpbin /nologo /dependents gap.exe > gap_exe_deps.txt 2>&1
echo DEPS_RC=%ERRORLEVEL% >> gap_exe_deps.txt
