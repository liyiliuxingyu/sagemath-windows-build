@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
cl.exe /nologo /EHsc /O2 resolver.cpp /Fe:resolver.exe /link dbghelp.lib > resolver_build.log 2>&1
echo RES=%ERRORLEVEL%
