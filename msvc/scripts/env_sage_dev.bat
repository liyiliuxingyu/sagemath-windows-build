@echo off
@REM Direct activation of the sage-dev conda environment without the mamba hook.
@REM [local native-Windows patch] mamba activate is unreliable when called from a
@REM non-interactive cmd; setting the environment explicitly is robust.
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1
set "CONDA_PREFIX=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev"
set "CONDA_DEFAULT_ENV=sage-dev"
set "CONDA_PYTHON_EXE=D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\python.exe"
set "PATH=%CONDA_PREFIX%;%CONDA_PREFIX%\Library\mingw-w64\bin;%CONDA_PREFIX%\Library\usr\bin;%CONDA_PREFIX%\Library\bin;%CONDA_PREFIX%\Scripts;%PATH%"
set "LIB=%CONDA_PREFIX%\Library\lib;%LIB%"
set "INCLUDE=%CONDA_PREFIX%\Library\include;%INCLUDE%"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
if exist "%CONDA_PREFIX%\etc\conda\activate.d" for %%f in ("%CONDA_PREFIX%\etc\conda\activate.d\*.bat") do call "%%f"
set "LDFLAGS="
set "FFLAGS="
@REM [T78 libs-scout] optional ports: Kenzo monolithic fas for embedded ECL (see T78_OPTIONAL_LIBS.md)
set "KENZO_FAS=D:/sn/winports/kenzo/kenzo.fasc"
