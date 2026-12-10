@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "INCLUDE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\Singular
clang-cl.exe /nologo /c /MD /O1 /std:c++14 -msse2 /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /DOM_NDEBUG /DLIBSINGULAR /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\Singular" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\Singular\svd" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\kernel" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\Singular\misc_ip.cc" /Fo"obj\misc_ip.obj" 2>&1
echo CL=%ERRORLEVEL%
lib /nologo /OUT:libSingular.lib obj\*.obj
echo LIB=%ERRORLEVEL%
copy /Y "libSingular.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libSingular.lib" >nul
