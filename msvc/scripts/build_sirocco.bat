@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
set S=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\sirocco\src\libsirocco-2.1.1
set B=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\sirocco
if not exist "%B%" mkdir "%B%"
copy /Y "%S%\lib\*.cpp" "%B%\" >nul
copy /Y "%S%\include\*.hpp" "%B%\" >nul
copy /Y "%S%\include\*.h" "%B%\" >nul
cd /d "%B%"
cl /nologo /c /O2 /MD /DNDEBUG /EHsc /W0 /D_CRT_SECURE_NO_WARNINGS /I. /I"%CONDA_PREFIX%\Library\include" icomplex.cpp interval.cpp mp_complex.cpp mp_icomplex.cpp mp_interval.cpp polynomial.cpp sirocco.cpp > compile.log 2>&1
echo CL_EXIT=%ERRORLEVEL% >> compile.log
lib /nologo /OUT:sirocco.lib *.obj >> compile.log 2>&1
echo LIB_EXIT=%ERRORLEVEL% >> compile.log
