@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\lcalc
del /q *.obj lcalc.lib compile.log 2>nul
cl /nologo /c /O2 /MD /DNDEBUG /EHsc /W0 /D_CRT_SECURE_NO_WARNINGS /DPRECISION_DOUBLE /I. /I"%CONDA_PREFIX%\Library\include" Ldokchitser.cc Lelliptic.cc Lgamma.cc Lglobals.cc Lmisc.cc Lnumbertheory.cc Lriemannsiegel.cc > compile.log 2>&1
echo CL_EXIT=%ERRORLEVEL% >> compile.log
lib /nologo /OUT:lcalc.lib *.obj >> compile.log 2>&1
echo LIB_EXIT=%ERRORLEVEL% >> compile.log
