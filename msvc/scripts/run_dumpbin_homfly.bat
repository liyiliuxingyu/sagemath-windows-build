@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /dependents "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\homfly\Library\bin\homfly.dll" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\homfly_deps.log 2>&1
echo EXIT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\homfly_deps.log
