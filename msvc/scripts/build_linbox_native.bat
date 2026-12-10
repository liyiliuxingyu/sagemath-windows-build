@echo off
rem Build FFLAS/LinBox-dependent modules natively with clang-cl.
rem Manual build integrated into the editable install via
rem patch_install_plan_linbox.py (meson's compiler is cl, which cannot
rem compile the LinBox headers).
set "ROOT=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports"
set "OUT=%ROOT%\linbox-modules"
set "SRC=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src"
set "BUILD=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312"
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "ENVLIB=%CONDA_PREFIX%\Library"
set "CYS=%CONDA_PREFIX%\Lib\site-packages\cysignals"
set "INC=/I %CONDA_PREFIX%\include /I %ENVLIB%\include /I %SRC% /I %SRC%\sage\ext /I %SRC%\sage\libs\flint /I %SRC%\sage\cpython /I %SRC%\sage\rings\finite_rings /I %CYS% /I %ROOT%\linbox-msvc\shim /I %ROOT%\linbox-msvc\include /I %ROOT%\fflas-msvc\include /I %ROOT%\givaro-msvc\include /I %ROOT%\givaro-msvc\include\givaro /I %ROOT%\givaro-msvc\shim"
set "CXXFLAGS=/nologo /c /MD /EHsc /std:c++14 /O2 /w /D_CRT_SECURE_NO_WARNINGS /D__STDC_NO_ATOMICS__ /FI"%ROOT%\givaro-msvc\shim\msvc_prelude_sage.h""
set "LIBS=%ROOT%\linbox-msvc\liblinbox.lib %ROOT%\givaro-msvc\givaro.lib"
set "LINKLIBS=python312.lib gmp.lib gmpxx.lib gf2x.lib flint.lib mpfr.lib ntl.lib signals.cp312-win_amd64.lib"
set "CY=cython.exe -3 --cplus -X auto_pickle=False -X autotestdict=False -X binding=True -X c_api_binop_methods=True -X cdivision=True -X cpow=True -X embedsignature=True -X fast_getattr=True -X legacy_implicit_noexcept=True -X preliminary_late_includes_cy28=True --embed-positions"
if not exist "%OUT%" mkdir "%OUT%"

rem --- liblinbox.lib (5 sources) ---
if not exist "%ROOT%\linbox-msvc\liblinbox.lib" (
  echo === liblinbox ===
  if not exist "%ROOT%\linbox-msvc\obj" mkdir "%ROOT%\linbox-msvc\obj"
  for %f in (linbox\util\error.C linbox\util\debug.C linbox\dummy.C linbox\randiter\mersenne-twister.C linbox\algorithms\diophantine-solver.C) do call :linbox_obj %f
)

rem --- Cython modules ---
cd /d "%SRC%"
for %m in (matrix_modn_dense_float matrix_modn_dense_double matrix_rational_sparse) do call :cython %m
cd /d "%OUT%"
for %m in (matrix_modn_dense_float matrix_modn_dense_double matrix_rational_sparse) do call :build %m
echo === copy modules into the meson build tree ===
for %m in (matrix_modn_dense_float matrix_modn_dense_double matrix_rational_sparse) do copy /Y "%OUT%\%m.pyd" "%BUILD%\src\sage\matrix\%m.cp312-win_amd64.pyd" >nul
echo === patch editable install plan ===
"%CONDA_PREFIX%\python.exe" D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\patch_install_plan_linbox.py
echo DONE
exit /b 0

:linbox_obj
clang-cl %CXXFLAGS% %INC% "%ROOT%\linalg-src\linbox-1.7.0\%*" /Fo"%ROOT%\linbox-msvc\obj\%~nf.obj" || exit /b 1
exit /b 0

:cython
"%CONDA_PREFIX%\Scripts\cython.exe" -3 --cplus -X auto_pickle=False -X autotestdict=False -X binding=True -X c_api_binop_methods=True -X cdivision=True -X cpow=True -X embedsignature=True -X fast_getattr=True -X legacy_implicit_noexcept=True -X preliminary_late_includes_cy28=True --embed-positions -I . -I "%BUILD%\src" -o "%OUT%\%~1.cpp" "%SRC%\sage\matrix\%~1.pyx" || exit /b 1
exit /b 0

:build
clang-cl %CXXFLAGS% %INC% "%OUT%\%~1.cpp" /Fo"%OUT%\%~1.obj" || exit /b 1
clang-cl /nologo /LD /MD /O2 "%OUT%\%~1.obj" /link /OUT:"%OUT%\%~1.pyd" %LIBS% /LIBPATH:"%CONDA_PREFIX%\libs" /LIBPATH:"%ENVLIB%\lib" /LIBPATH:"%CYS%" %LINKLIBS% || exit /b 1
exit /b 0