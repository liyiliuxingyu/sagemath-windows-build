@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys
if not exist obj\polys_clapsing.obj.bak (echo NO_BACKUP >> restore_dll.log & goto :done)
copy /Y obj\polys_clapsing.obj.bak obj\polys_clapsing.obj >nul
lib /nologo /OUT:libpolys.lib obj\*.obj > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\restore_dll.log 2>&1
echo LIBPOLYS=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\restore_dll.log
if errorlevel 1 goto :done
copy /Y libpolys.lib "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\dll_stage\libpolys.lib" >nul
copy /Y libpolys.lib "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\lib\libpolys.lib" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python gen_def2.py >> restore_dll.log 2>&1
echo GENDEF=%ERRORLEVEL% >> restore_dll.log
"%VCToolsInstallDir%bin\Hostx64\x64\link.exe" /nologo /DLL /OUT:install\lib\libSingular.dll /IMPLIB:install\lib\libSingular.lib /DEF:exports.def /MACHINE:X64 /MAP:libSingular.map dllmain.obj xalloc_stubs.obj dll_stage\libSingular.lib dll_stage\libkernel.lib dll_stage\libpolys.lib dll_stage\factory.lib dll_stage\singular_resources.lib flint.lib ntl.lib gmp.lib mpfr.lib gf2x.lib >> restore_dll.log 2>&1
echo DLL=%ERRORLEVEL% >> restore_dll.log
if errorlevel 1 goto :done
copy /Y "install\lib\libSingular.dll" "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\libSingular.dll" >nul
echo COPY=%ERRORLEVEL% >> restore_dll.log
:done
