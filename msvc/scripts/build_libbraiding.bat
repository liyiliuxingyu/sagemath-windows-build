@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
set B=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\braiding
if not exist "%B%" mkdir "%B%"
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\libbraiding\src\libbraiding-1.3.2\lib\braiding.cpp" "%B%\" >nul
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\libbraiding\src\libbraiding-1.3.2\lib\cbraid.cpp" "%B%\" >nul
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\libbraiding\src\libbraiding-1.3.2\lib\*.h" "%B%\" >nul
cd /d "%B%"
cl /nologo /c /O2 /MD /DNDEBUG /EHsc /W0 /D_CRT_SECURE_NO_WARNINGS /I. braiding.cpp cbraid.cpp > compile.log 2>&1
echo CL_EXIT=%ERRORLEVEL% >> compile.log
lib /nologo /OUT:braiding.lib *.obj >> compile.log 2>&1
echo LIB_EXIT=%ERRORLEVEL% >> compile.log
