@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
cd /d D:\sn\sage-10.10
echo ==== docbuild help ====
sage --docbuild --help
echo DOCBUILD_HELP_EXIT=%ERRORLEVEL%
echo ==== docbuild -D ====
sage --docbuild -D | findstr /B /R "en/faq reference/graphs" 
echo DOCBUILD_LIST_EXIT=%ERRORLEVEL%
echo ==== rebuild -b ====
sage -b
echo BUILD_EXIT=%ERRORLEVEL%
