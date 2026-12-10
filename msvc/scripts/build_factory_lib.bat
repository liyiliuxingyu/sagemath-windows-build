@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\factory_build
lib /nologo /OUT:factory_new.lib obj\*.obj
echo LIB=%ERRORLEVEL%
dir factory_new.lib
