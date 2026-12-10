@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
dumpbin /nologo /symbols obj\libgap-api.cl.obj > api_symbols.txt 2>&1
echo RC=%ERRORLEVEL% >> api_symbols.txt
