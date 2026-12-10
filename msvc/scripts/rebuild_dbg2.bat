@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "INCLUDE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys_rebuild
clang-cl.exe /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /OM_NDEBUG /DSINGULAR /DDISABLE_GMP_CPP /DNOSTREAMIO /DHAVE_VSNPRINTF /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /DHAVE_NTL /DHAVE_FLINT /DHAVE_STRING_H /DHAVE_STDLIB_H /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys\polys\simpleideals.cc" /Fo"obj\polys_simpleideals.obj" 2>&1
echo C1=%ERRORLEVEL%
lib /nologo /OUT:libpolys_new.lib obj\*.obj
copy /Y "libpolys_new.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\libpolys.lib" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\Singular
clang-cl.exe /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /OM_NDEBUG /DLIBSINGULAR /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\Singular" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\Singular\svd" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\kernel" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\Singular\iparith.cc" /Fo"obj\iparith.obj" 2>&1
echo C2=%ERRORLEVEL%
lib /nologo /OUT:libSingular_static.lib obj\*.obj
copy /Y "libSingular_static.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\libSingular.lib" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python gen_def2.py
link.exe /nologo /DLL /OUT:install\lib\libSingular.dll /IMPLIB:install\lib\libSingular.lib /DEF:exports.def /MACHINE:X64 /MAP:libSingular.map crashdump.obj dllmain.obj xalloc_stubs.obj dll_stage\libSingular.lib dll_stage\libkernel.lib dll_stage\libpolys.lib dll_stage\factory.lib dll_stage\singular_resources.lib flint.lib ntl.lib gmp.lib mpfr.lib gf2x.lib > link_dll_dbg2.log 2>&1
echo DLL=%ERRORLEVEL%
copy /Y "install\lib\libSingular.dll" "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\libSingular.dll" >nul
echo COPY=%ERRORLEVEL%
