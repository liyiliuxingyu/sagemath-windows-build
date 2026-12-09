@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\singular-port
python -u -c "from sage.features.all import all_features; fs=list(all_features()); print('features:', len(fs)); print([f.name for f in fs[:5]])" > D:\sn\singular-port\test_features2.log 2>&1
echo FEAT2_RC=%ERRORLEVEL% >> D:\sn\singular-port\test_features2.log
