@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "INCLUDE=D:\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
call "D:\sn\singular-port\build_resources.bat" > "D:\sn\singular-port\final_res.log" 2>&1
copy /Y "D:\sn\singular-port\resources\singular_resources.lib" "D:\sn\singular-port\install\lib\singular_resources.lib" >nul
copy /Y "D:\sn\singular-port\resources\singular_resources.lib" "D:\sn\singular-port\dll_stage\singular_resources.lib" >nul
cd /d D:\sn\singular-port\libpolys
clang-cl.exe /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /DOM_NDEBUG /DSINGULAR /DDISABLE_GMP_CPP /DNOSTREAMIO /DHAVE_VSNPRINTF /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /DHAVE_NTL /DHAVE_FLINT /DHAVE_STRING_H /DHAVE_STDLIB_H /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular\svd" /I "D:\sn\sage-10.10\subprojects\singular\kernel" /I "D:\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\sn\singular-port\libpolys" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\libpolys\polys\monomials\ring.cc" /Fo"obj\polys_monomials_ring.obj" 2>&1
echo LPCL=%ERRORLEVEL%
lib /nologo /OUT:libpolys.lib obj\*.obj
echo LPLIB=%ERRORLEVEL%
copy /Y "libpolys.lib" "D:\sn\singular-port\install\lib\libpolys.lib" >nul
copy /Y "libpolys.lib" "D:\sn\singular-port\dll_stage\libpolys.lib" >nul
cd /d D:\sn\singular-port\Singular
clang-cl.exe /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /DOM_NDEBUG /DLIBSINGULAR /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular\svd" /I "D:\sn\sage-10.10\subprojects\singular\kernel" /I "D:\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\sn\singular-port\libpolys" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\Singular\misc_ip.cc" /Fo"obj\misc_ip.obj" 2>&1
echo C1=%ERRORLEVEL%
clang-cl.exe /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /DOM_NDEBUG /DLIBSINGULAR /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular\svd" /I "D:\sn\sage-10.10\subprojects\singular\kernel" /I "D:\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\sn\singular-port\libpolys" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\Singular\iplib.cc" /Fo"obj\iplib.obj" 2>&1
echo C2=%ERRORLEVEL%
clang-cl.exe /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /DOM_NDEBUG /DLIBSINGULAR /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular\svd" /I "D:\sn\sage-10.10\subprojects\singular\kernel" /I "D:\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\sn\singular-port\libpolys" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\Singular\ipid.cc" /Fo"obj\ipid.obj" 2>&1
echo C3=%ERRORLEVEL%
clang-cl.exe /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /DOM_NDEBUG /DLIBSINGULAR /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular\svd" /I "D:\sn\sage-10.10\subprojects\singular\kernel" /I "D:\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\sn\singular-port\libpolys" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\Singular\iparith.cc" /Fo"obj\iparith.obj" 2>&1
echo C4=%ERRORLEVEL%
clang-cl.exe /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /DOM_NDEBUG /DLIBSINGULAR /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /I "D:\sn\sage-10.10\subprojects\singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular" /I "D:\sn\sage-10.10\subprojects\singular\Singular\svd" /I "D:\sn\sage-10.10\subprojects\singular\kernel" /I "D:\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\sn\singular-port\libpolys" /I "D:\sn\singular-port\include" /I "D:\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\sn\sage-10.10\subprojects\singular\Singular\subexpr.cc" /Fo"obj\subexpr.obj" 2>&1
echo C5=%ERRORLEVEL%
lib /nologo /OUT:libSingular_static.lib obj\*.obj
echo SLIB=%ERRORLEVEL%
copy /Y "libSingular_static.lib" "D:\sn\singular-port\dll_stage\libSingular.lib" >nul
cd /d D:\sn\singular-port
python gen_def2.py
link.exe /nologo /DLL /OUT:install\lib\libSingular.dll /IMPLIB:install\lib\libSingular.lib /DEF:exports.def /MACHINE:X64 dllmain.obj xalloc_stubs.obj dll_stage\libSingular.lib dll_stage\libkernel.lib dll_stage\libpolys.lib dll_stage\factory.lib dll_stage\singular_resources.lib flint.lib ntl.lib gmp.lib mpfr.lib gf2x.lib > link_dll.log 2>&1
echo DLL=%ERRORLEVEL%
copy /Y "install\lib\libSingular.dll" "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\libSingular.dll" >nul
echo DLLCOPY=%ERRORLEVEL%
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/libs/singular/function.cp312-win_amd64.pyd" "src/sage/libs/singular/ring.cp312-win_amd64.pyd" > "D:\sn\singular-port\final_mods.log" 2>&1
echo MODS=%ERRORLEVEL%
