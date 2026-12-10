@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /nologo /dependents "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\libgap.dll" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libgap_deps.log 2>&1
echo === gap.exe === >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libgap_deps.log
dumpbin /nologo /dependents "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\gap.exe" >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libgap_deps.log 2>&1
