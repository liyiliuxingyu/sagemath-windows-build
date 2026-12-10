@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /nologo /dependents "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl\ecl.dll" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ecl_deps.log 2>&1
