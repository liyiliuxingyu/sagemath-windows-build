@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /nologo /exports "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\libgap.dll" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\exports.txt" 2>&1
echo EXPORTS_RC=%ERRORLEVEL% >> "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\exports.txt"
