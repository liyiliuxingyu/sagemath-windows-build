@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /nologo /headers "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\gap.exe" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\headers.txt" 2>&1
