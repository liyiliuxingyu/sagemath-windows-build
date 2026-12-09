@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "INCLUDE=D:\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
cd /d D:\sn\singular-port\Singular
clang-cl.exe /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /OM_NDEBUG /DLIBSINGULAR /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular\svd" /I "D:\sn\sage-10.10\subprojects\singular\kernel" /I "D:\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\sn\singular-port\libpolys" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\Singular\ipshell.cc" /Fo"obj\ipshell.obj" 2>&1
echo C1=%ERRORLEVEL%
clang-cl.exe /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /OM_NDEBUG /DLIBSINGULAR /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular\svd" /I "D:\sn\sage-10.10\subprojects\singular\kernel" /I "D:\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\sn\singular-port\libpolys" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\Singular\iparith.cc" /Fo"obj\iparith.obj" 2>&1
echo C2=%ERRORLEVEL%
clang-cl.exe /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /OM_NDEBUG /DLIBSINGULAR /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular\svd" /I "D:\sn\sage-10.10\subprojects\singular\kernel" /I "D:\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\sn\singular-port\libpolys" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\Singular\ipid.cc" /Fo"obj\ipid.obj" 2>&1
echo C3=%ERRORLEVEL%
clang-cl.exe /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /OM_NDEBUG /DLIBSINGULAR /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular\svd" /I "D:\sn\sage-10.10\subprojects\singular\kernel" /I "D:\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\sn\singular-port\libpolys" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\Singular\ipassign.cc" /Fo"obj\ipassign.obj" 2>&1
echo C4=%ERRORLEVEL%
lib /nologo /OUT:libSingular_static.lib obj\*.obj
echo LIB=%ERRORLEVEL%
copy /Y "libSingular_static.lib" "D:\sn\singular-port\dll_stage\libSingular.lib" >nul
cd /d D:\sn\singular-port
python gen_def2.py
link.exe /nologo /DLL /OUT:install\lib\libSingular.dll /IMPLIB:install\lib\libSingular.lib /DEF:exports.def /MACHINE:X64 /MAP:libSingular.map dllmain.obj xalloc_stubs.obj dll_stage\libSingular.lib dll_stage\libkernel.lib dll_stage\libpolys.lib dll_stage\factory.lib dll_stage\singular_resources.lib flint.lib ntl.lib gmp.lib mpfr.lib gf2x.lib > link_dll_final.log 2>&1
echo DLL=%ERRORLEVEL%
copy /Y "install\lib\libSingular.dll" "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\libSingular.dll" >nul
echo COPY=%ERRORLEVEL%
