@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "INCLUDE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys
clang-cl.exe /nologo /c /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /W0 /FI compat.h /FI intrin.h /FI string.h /DSING_NDEBUG /DOM_NDEBUG /DSINGULAR /DDISABLE_GMP_CPP /DNOSTREAMIO /DHAVE_VSNPRINTF /DHAVE_RINGS /DHAVE_PLURAL /DHAVE_SHIFTBBA /DHAVE_NTL /DHAVE_FLINT /DHAVE_STRING_H /DHAVE_STDLIB_H /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys\polys" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\libpolys\polys\monomials\ring.cc" /Fo"obj\polys_monomials_ring.obj" 2>&1
echo CL=%ERRORLEVEL%
lib /nologo /OUT:libpolys.lib obj\*.obj
echo LIB=%ERRORLEVEL%
copy /Y "libpolys.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libpolys.lib" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
ninja -C build/cp312 "src/sage/libs/singular/ring.cp312-win_amd64.pyd" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\relink_ring.log" 2>&1
echo NINJA=%ERRORLEVEL%
set "MESONPY_EDITABLE_SKIP=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312"
set "SINGULARPATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\share\singular\LIB"
set "SINGULAR_ROOT_DIR=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install"
set "PATH=%CONDA_PREFIX%\Library\bin;%PATH%"
python -u "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t_rings.py" 2>&1
echo PYEXIT=%ERRORLEVEL%
