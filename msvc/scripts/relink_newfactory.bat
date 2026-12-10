@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "PATH=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin;%PATH%"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python gen_def2.py
link.exe /nologo /DLL /OUT:install\lib\libSingular.dll /IMPLIB:install\lib\libSingular.lib /DEF:exports.def /MACHINE:X64 /DEBUG /PDB:install\lib\libSingular.pdb /MAP:libSingular.map crashdump.obj dllmain.obj xalloc_stubs.obj dll_stage\libSingular.lib dll_stage\libkernel.lib dll_stage\libpolys.lib dll_stage\factory.lib dll_stage\singular_resources.lib flint.lib ntl.lib gmp.lib mpfr.lib gf2x.lib > link_dll_newfactory.log 2>&1
echo DLL=%ERRORLEVEL%
copy /Y "install\lib\libSingular.dll" "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\libSingular.dll" >nul
echo COPY=%ERRORLEVEL%
