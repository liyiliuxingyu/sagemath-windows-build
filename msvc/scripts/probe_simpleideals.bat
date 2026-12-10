@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "INCLUDE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
clang-cl.exe /nologo /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /DOM_NDEBUG /DSINGULAR /DDISABLE_GMP_CPP /DNOSTREAMIO /DHAVE_VSNPRINTF /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /DHAVE_NTL /DHAVE_FLINT /DHAVE_STRING_H /DHAVE_STDLIB_H /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys\polys\simpleideals.cc" /Foprobe_simpleideals.obj 2>&1
echo C=%ERRORLEVEL%
dumpbin /disasm probe_simpleideals.obj | findstr /C:"idInit" /C:"10h" /C:"14h" /C:"0Ch" /C:"8]"
