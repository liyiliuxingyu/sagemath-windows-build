@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
set "PYTHONFAULTHANDLER=1"
cd /d D:\sn\sage-10.10
python -m sage.doctest --warn-long 5.0 --random-seed=1 "src/sage/libs/gap/element.pyx" > D:\sn\singular-port\doctest_element_inner.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\doctest_element_inner.log
