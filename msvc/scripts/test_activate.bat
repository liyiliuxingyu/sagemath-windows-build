@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "C:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev
echo ACTIVATE_EXIT=%ERRORLEVEL%
echo CONDA_PREFIX=%CONDA_PREFIX%
where python
echo WHERE_EXIT=%ERRORLEVEL%
