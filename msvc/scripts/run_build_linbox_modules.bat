@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\sn\sage-10.10\src
set "CY=cython.exe -3 --cplus -X auto_pickle=False -X autotestdict=False -X binding=True -X c_api_binop_methods=True -X cdivision=True -X cpow=True -X embedsignature=True -X fast_getattr=True -X legacy_implicit_noexcept=True -X preliminary_late_includes_cy28=True --embed-positions -I . -I D:\sn\sage-10.10\build\cp312\src"
"%CONDA_PREFIX%\Scripts\cython.exe" -3 --cplus -X auto_pickle=False -X autotestdict=False -X binding=True -X c_api_binop_methods=True -X cdivision=True -X cpow=True -X embedsignature=True -X fast_getattr=True -X legacy_implicit_noexcept=True -X preliminary_late_includes_cy28=True --embed-positions -I . -I D:\sn\sage-10.10\build\cp312\src -o D:\sn\winports\linbox-modules\matrix_modn_dense_float.cpp sage\matrix\matrix_modn_dense_float.pyx > D:\sn\singular-port\cython_modn_float.log 2>&1
echo CYTHON_RC=%ERRORLEVEL% >> D:\sn\singular-port\cython_modn_float.log
"%CONDA_PREFIX%\Scripts\cython.exe" -3 --cplus -X auto_pickle=False -X autotestdict=False -X binding=True -X c_api_binop_methods=True -X cdivision=True -X cpow=True -X embedsignature=True -X fast_getattr=True -X legacy_implicit_noexcept=True -X preliminary_late_includes_cy28=True --embed-positions -I . -I D:\sn\sage-10.10\build\cp312\src -o D:\sn\winports\linbox-modules\matrix_rational_sparse.cpp sage\matrix\matrix_rational_sparse.pyx > D:\sn\singular-port\cython_rational_sparse.log 2>&1
echo CYTHON2_RC=%ERRORLEVEL% >> D:\sn\singular-port\cython_rational_sparse.log
cd /d D:\sn\winports\linbox-modules
set "PYINC=%CONDA_PREFIX%\include"
set "ENVLIB=%CONDA_PREFIX%\Library"
set "SAGE=D:\sn\sage-10.10\src"
set "CYS=%CONDA_PREFIX%\Lib\site-packages\cysignals"
set "INC=/I %PYINC% /I %ENVLIB%\include /I %SAGE% /I %SAGE%\sage\ext /I %SAGE%\sage\libs\flint /I %SAGE%\sage\cpython /I %SAGE%\sage\rings\finite_rings /I %CYS% /I D:\sn\winports\linbox-msvc\shim /I D:\sn\winports\linbox-msvc\include /I D:\sn\winports\fflas-msvc\include /I D:\sn\winports\givaro-msvc\include /I D:\sn\winports\givaro-msvc\include\givaro /I D:\sn\winports\givaro-msvc\shim"
clang-cl /nologo /c /MD /EHsc /std:c++14 /O2 /w /D_CRT_SECURE_NO_WARNINGS /D__STDC_NO_ATOMICS__ /FI"D:\sn\winports\givaro-msvc\shim\msvc_prelude_sage.h" %INC% matrix_modn_dense_float.cpp /Fomatrix_modn_dense_float.obj > D:\sn\singular-port\compile_modn_float.log 2>&1
echo COMPILE_RC=%ERRORLEVEL% >> D:\sn\singular-port\compile_modn_float.log
clang-cl /nologo /c /MD /EHsc /std:c++14 /O2 /w /D_CRT_SECURE_NO_WARNINGS /D__STDC_NO_ATOMICS__ /FI"D:\sn\winports\givaro-msvc\shim\msvc_prelude_sage.h" %INC% matrix_rational_sparse.cpp /Fomatrix_rational_sparse.obj > D:\sn\singular-port\compile_rational_sparse.log 2>&1
echo COMPILE_RC=%ERRORLEVEL% >> D:\sn\singular-port\compile_rational_sparse.log