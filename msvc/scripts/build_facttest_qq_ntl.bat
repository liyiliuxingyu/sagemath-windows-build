@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "INCLUDE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
clang-cl.exe /c /MD /O1 /W0 -Wno-c++11-narrowing /std:c++14 /FI compat.h /FI intrin.h /DHAVE_NTL /DHAVE_FLINT /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\include\factory" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\include" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\subprojects\singular\factory" /I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include" facttest_qq.cpp /Fofacttest_qq_ntl.obj > facttest_qq_ntl_build.log 2>&1
echo C=%ERRORLEVEL% >> facttest_qq_ntl_build.log
if errorlevel 1 goto :done
"%VCToolsInstallDir%bin\Hostx64\x64\link.exe" /nologo /OUT:facttest_qq_ntl.exe facttest_qq_ntl.obj factory_build\factory_new.lib gmp.lib mpfr.lib ntl.lib flint.lib gf2x.lib >> facttest_qq_ntl_build.log 2>&1
echo L=%ERRORLEVEL% >> facttest_qq_ntl_build.log
if errorlevel 1 goto :done
facttest_qq_ntl.exe > facttest_qq_ntl_run.log 2>&1
echo R=%ERRORLEVEL% >> facttest_qq_ntl_run.log
:done
