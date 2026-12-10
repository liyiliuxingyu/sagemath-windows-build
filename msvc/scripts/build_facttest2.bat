@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "INCLUDE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
clang-cl.exe /c /MD /O1 /W0 -Wno-c++11-narrowing /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\include\factory" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\factory" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" facttest.cpp /Fofacttest.obj 2>&1
echo C1=%ERRORLEVEL%
link.exe /nologo /OUT:facttest2.exe /MAP:facttest2.map facttest.obj factory_build\factory_new.lib gmp.lib mpfr.lib ntl.lib flint.lib gf2x.lib > facttest2_link.log 2>&1
echo L=%ERRORLEVEL%
facttest2.exe
echo RUN=%ERRORLEVEL%
