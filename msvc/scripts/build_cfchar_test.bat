@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "INCLUDE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
clang-cl.exe /c /MD /O1 /W0 -Wno-c++11-narrowing /std:c++14 /FI intrin.h /DHAVE_NTL /DHAVE_FLINT /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\include\factory" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\factory" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\factory\cf_char.cc" /Fo test_cfchar.obj > cfchar_err.log 2>&1
echo C=%ERRORLEVEL%
findstr /N /C:"error" cfchar_err.log | more
