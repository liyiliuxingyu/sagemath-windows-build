@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "INCLUDE=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim;D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include;%INCLUDE%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
if not exist dll_stage mkdir dll_stage
cd Singular
lib /nologo /OUT:libSingular_static.lib obj\*.obj
echo STATIC_LIB=%ERRORLEVEL%
copy /Y "libSingular_static.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\libSingular.lib" >nul
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libkernel.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\" >nul
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libpolys.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\" >nul
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\factory.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\" >nul
copy /Y "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\singular_resources.lib" "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python gen_def.py
link.exe /nologo /DLL /OUT:install\lib\libSingular.dll /IMPLIB:install\lib\libSingular.lib /DEF:exports.def /MACHINE:X64 dllmain.obj dll_stage\libSingular.lib dll_stage\libkernel.lib dll_stage\libpolys.lib dll_stage\factory.lib dll_stage\singular_resources.lib flint.lib ntl.lib gmp.lib mpfr.lib gf2x.lib > link_dll.log 2>&1
echo LINK=%ERRORLEVEL%
dir install\lib\libSingular.*
