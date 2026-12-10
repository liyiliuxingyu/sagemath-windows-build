@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /nologo /exports D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libSingular.dll > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\sing_exports.txt 2>&1
