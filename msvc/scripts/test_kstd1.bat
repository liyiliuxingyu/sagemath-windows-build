@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "INCLUDE=D:\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
cd /d D:\sn\singular-port
clang-cl.exe /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /OM_NDEBUG /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\sn\sage-10.10\subprojects\singular\kernel" /I "D:\sn\singular-port\libpolys" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\kernel\GBEngine\kstd1.cc" /Fo kstd1_test.obj > kstd1_err.log 2>&1
echo C=%ERRORLEVEL%
findstr /N /C:"error:" kstd1_err.log
