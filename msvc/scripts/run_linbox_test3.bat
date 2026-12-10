@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "GMP=%CONDA_PREFIX%\Library"
set "INC=/I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc\include /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\fflas-msvc\include /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include\givaro /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\shim /I %GMP%\include"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
clang-cl /nologo /c /MD /EHsc /std:c++14 /O2 /w /FI"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\shim\msvc_prelude_sage.h" %INC% linbox_test1.cpp /Folinbox_test3_clang.obj > linbox_test3_clang.log 2>&1
echo CLANG_RC=%ERRORLEVEL% >> linbox_test3_clang.log