@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "ENVLIB=%CONDA_PREFIX%\Library"
set "INC=/I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc\include /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\fflas-msvc\include /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\include\givaro /I D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\shim /I %ENVLIB%\include"
set "SRC=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linalg-src\linbox-1.7.0"
set "OUT=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc\obj"
set "LOG=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\linbox_build.log"
if not exist "%OUT%" mkdir "%OUT%"
del /q "%LOG%" 2>nul
set "CC=clang-cl"
%CC% /nologo /c /MD /EHsc /std:c++14 /O2 /w /FI"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\shim\msvc_prelude_sage.h" %INC% "%SRC%\linbox\util\error.C" /Fo"%OUT%\error.obj" >> "%LOG%" 2>&1
echo error_rc=%ERRORLEVEL% >> "%LOG%"
%CC% /nologo /c /MD /EHsc /std:c++14 /O2 /w /FI"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\shim\msvc_prelude_sage.h" %INC% "%SRC%\linbox\util\debug.C" /Fo"%OUT%\debug.obj" >> "%LOG%" 2>&1
echo debug_rc=%ERRORLEVEL% >> "%LOG%"
%CC% /nologo /c /MD /EHsc /std:c++14 /O2 /w /FI"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\shim\msvc_prelude_sage.h" %INC% "%SRC%\linbox\dummy.C" /Fo"%OUT%\dummy.obj" >> "%LOG%" 2>&1
echo dummy_rc=%ERRORLEVEL% >> "%LOG%"
%CC% /nologo /c /MD /EHsc /std:c++14 /O2 /w /FI"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\shim\msvc_prelude_sage.h" %INC% "%SRC%\linbox\randiter\mersenne-twister.C" /Fo"%OUT%\mersenne.obj" >> "%LOG%" 2>&1
echo mersenne_rc=%ERRORLEVEL% >> "%LOG%"
%CC% /nologo /c /MD /EHsc /std:c++14 /O2 /w /FI"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\shim\msvc_prelude_sage.h" %INC% "%SRC%\linbox\algorithms\diophantine-solver.C" /Fo"%OUT%\diophantine.obj" >> "%LOG%" 2>&1
echo diophantine_rc=%ERRORLEVEL% >> "%LOG%"
lib /nologo /OUT:"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc\liblinbox.lib" "%OUT%\error.obj" "%OUT%\debug.obj" "%OUT%\dummy.obj" "%OUT%\mersenne.obj" "%OUT%\diophantine.obj" >> "%LOG%" 2>&1
echo lib_rc=%ERRORLEVEL% >> "%LOG%"
type "%LOG%" | findstr /C:"_rc=" /C:"error"