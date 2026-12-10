@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "INCLUDE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
copy /Y "resources\singular_resources.lib" "install\lib\singular_resources.lib" >nul
clang-cl.exe /nologo /MD /O1 /std:c++14 -msse2 -fno-delete-null-pointer-checks /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" "test_resources.cc" "install\lib\singular_resources.lib" /Fe:test_resources.exe 2>&1
echo BUILD=%ERRORLEVEL%
test_resources.exe 2>&1
echo RUN=%ERRORLEVEL%
