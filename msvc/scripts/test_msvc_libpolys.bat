@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "INCLUDE=D:\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
cd /d D:\sn\singular-port\libpolys
cl /nologo /c /MD /O1 /std:c++14 /W0 /FI compat.h /DSING_NDEBUG /DOM_NDEBUG /I "D:\sn\singular-port\libpolys" /I "D:\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\libpolys\misc\intvec.cc" /Fo"obj\msvc_test_intvec.obj" 2>&1
echo CL_EXIT=%ERRORLEVEL%
