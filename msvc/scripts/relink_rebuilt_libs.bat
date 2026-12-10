@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\libpolys_rebuild
lib /nologo /OUT:libpolys_new.lib obj\*.obj
echo LP=%ERRORLEVEL%
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\kernel_rebuild
lib /nologo /OUT:libkernel_new.lib obj\*.obj
echo K=%ERRORLEVEL%
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
copy /Y "libpolys_rebuild\libpolys_new.lib" "dll_stage\libpolys.lib" >nul
copy /Y "kernel_rebuild\libkernel_new.lib" "dll_stage\libkernel.lib" >nul
copy /Y "libpolys_rebuild\libpolys_new.lib" "install\lib\libpolys.lib" >nul
copy /Y "kernel_rebuild\libkernel_new.lib" "install\lib\libkernel.lib" >nul
python gen_def2.py
link.exe /nologo /DLL /OUT:install\lib\libSingular.dll /IMPLIB:install\lib\libSingular.lib /DEF:exports.def /MACHINE:X64 /DEBUG /PDB:install\lib\libSingular.pdb /MAP:libSingular.map crashdump.obj dllmain.obj xalloc_stubs.obj dll_stage\libSingular.lib dll_stage\libkernel.lib dll_stage\libpolys.lib dll_stage\factory.lib dll_stage\singular_resources.lib flint.lib ntl.lib gmp.lib mpfr.lib gf2x.lib > link_dll_rebuilt.log 2>&1
echo DLL=%ERRORLEVEL%
copy /Y "install\lib\libSingular.dll" "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\libSingular.dll" >nul
echo COPY=%ERRORLEVEL%
