@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "INCLUDE=D:\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
cd /d D:\sn\singular-port\resources
clang-cl.exe /nologo /c /MD /O1 /FI rescompat.h /FI string.h /TC /W0 /DSING_NDEBUG /DOM_NDEBUG /I "D:\sn\singular-port\resources" /I "D:\sn\sage-10.10\subprojects\singular\resources" /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\resources\omFindExec.c" /Fo"omFindExec.obj" 2>&1
echo omFindExec=%ERRORLEVEL%
clang-cl.exe /nologo /c /MD /O1 /FI rescompat.h /FI string.h /TC /W0 /DSING_NDEBUG /DOM_NDEBUG /I "D:\sn\singular-port\resources" /I "D:\sn\sage-10.10\subprojects\singular\resources" /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\resources\fegetopt.c" /Fo"fegetopt.obj" 2>&1
echo fegetopt=%ERRORLEVEL%
clang-cl.exe /nologo /c /MD /O1 /FI rescompat.h /FI string.h  /W0 /DSING_NDEBUG /DOM_NDEBUG /I "D:\sn\singular-port\resources" /I "D:\sn\sage-10.10\subprojects\singular\resources" /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\resources\feResource.cc" /Fo"feResource.obj" 2>&1
echo feResource=%ERRORLEVEL%
clang-cl.exe /nologo /c /MD /O1 /FI rescompat.h /FI string.h  /W0 /DSING_NDEBUG /DOM_NDEBUG /I "D:\sn\singular-port\resources" /I "D:\sn\sage-10.10\subprojects\singular\resources" /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\resources\feFopen.cc" /Fo"feFopen.obj" 2>&1
echo feFopen=%ERRORLEVEL%
lib /nologo /OUT:singular_resources.lib *.obj
echo LIB=%ERRORLEVEL%
