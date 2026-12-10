@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "INCLUDE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys
clang-cl.exe /nologo /c /MD /O1 /std:c++14 /W0 /DSING_NDEBUG /DOM_NDEBUG /Dp_Procs_Static /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys\polys\p_Procs_Generate.cc" /Fo"p_Procs_Generate.obj" 2>&1
echo CL_EXIT=%ERRORLEVEL%
clang-cl.exe /nologo /MD p_Procs_Generate.obj /Fe:p_Procs_Generate.exe 2>&1
echo LINK_EXIT=%ERRORLEVEL%
p_Procs_Generate.exe > polys\templates\p_Procs.inc
echo GEN_EXIT=%ERRORLEVEL%
dir polys\templates
