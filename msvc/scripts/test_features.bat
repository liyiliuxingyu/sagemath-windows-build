@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\singular-port
python -u -c "import sage.features, pkgutil, importlib; print('path:', sage.features.__path__); mods=list(pkgutil.iter_modules(sage.features.__path__, 'sage.features.')); print('mods:', len(mods)); print(mods[:8]); import sage.features.all as fa; fs=list(fa.all_features()); print('features:', len(fs)); print([f.name for f in fs[:5]])" > D:\sn\singular-port\test_features.log 2>&1
echo RC=%ERRORLEVEL% >> D:\sn\singular-port\test_features.log
