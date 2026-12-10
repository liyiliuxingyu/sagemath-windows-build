@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\coxeter3
del /q *.obj coxeter3.lib compile.log 2>nul
cl /nologo /c /O2 /MD /DNDEBUG /DFAST /DALLTRUE /EHsc /W0 /D_CRT_SECURE_NO_WARNINGS /FImsvc_compat_coxeter.h /I. *.cpp > compile.log 2>&1
echo CL_EXIT=%ERRORLEVEL% >> compile.log
lib /nologo /OUT:coxeter3.lib *.obj >> compile.log 2>&1
echo LIB_EXIT=%ERRORLEVEL% >> compile.log
