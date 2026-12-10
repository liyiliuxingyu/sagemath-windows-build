@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "INCLUDE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys
if exist obj\polys_clapsing.obj.bak del obj\polys_clapsing.obj.bak
if exist obj\polys_clapsing.obj copy /Y obj\polys_clapsing.obj obj\polys_clapsing.obj.bak >nul
clang-cl.exe /nologo /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /DOM_NDEBUG /DHAVE_NTL /DHAVE_FLINT /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys\polys\clapsing.cc" /Fo"obj\polys_clapsing.obj" > "obj\polys_clapsing_ntl.log" 2>&1
echo CLAPSE_COMPILE=%ERRORLEVEL% >> "obj\polys_clapsing_ntl.log"
if errorlevel 1 goto :done
lib /nologo /OUT:libpolys.lib obj\*.obj >> "obj\polys_clapsing_ntl.log" 2>&1
echo LIBPOLYS=%ERRORLEVEL% >> "obj\polys_clapsing_ntl.log"
copy /Y libpolys.lib "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\libpolys.lib" >nul
copy /Y libpolys.lib "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libpolys.lib" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
call relink_ntl_factory.bat > relink_after_clapsing.log 2>&1
echo RELINK_RC=%ERRORLEVEL% >> relink_after_clapsing.log
:done
