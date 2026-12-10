@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
lib /nologo /def:"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\lib\libgap.def" /MACHINE:X64 /OUT:"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\lib\libgap.lib" > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libgap_lib.log 2>&1
echo LIB_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libgap_lib.log
