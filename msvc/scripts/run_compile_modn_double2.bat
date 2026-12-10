@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "PYINC=%CONDA_PREFIX%\include"
set "ENVLIB=%CONDA_PREFIX%\Library"
set "SAGE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src"
set "CYS=%CONDA_PREFIX%\Lib\site-packages\cysignals"
set "INC=/I %PYINC% /I %ENVLIB%\include /I %SAGE% /I %SAGE%\sage\ext /I %SAGE%\sage\libs\flint /I %SAGE%\sage\cpython /I %SAGE%\sage\rings\finite_rings /I %CYS% /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc\shim /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc\include /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\fflas-msvc\include /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include\givaro /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\shim"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-modules
clang-cl /nologo /c /MD /EHsc /std:c++14 /O2 /w /D_CRT_SECURE_NO_WARNINGS /D__STDC_NO_ATOMICS__ /FI"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\shim\msvc_prelude_sage.h" %INC% matrix_modn_dense_double.cpp /Fomatrix_modn_dense_double.obj > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\compile_modn_double2.log 2>&1
echo COMPILE_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\compile_modn_double2.log