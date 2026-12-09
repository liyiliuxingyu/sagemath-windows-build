@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat" sage-dev >nul
set "PATH=D:\sn\winports\gap-msvc;%CONDA_PREFIX%\Library\bin;%PATH%"
cd /d D:\sn\sage-10.10
sage -c "import sage.all; from sage.all import SymmetricGroup; G=SymmetricGroup(4); print(G.order()); print(list(G)[:3]); from sage.libs.gap.libgap import libgap; print(libgap.eval('Size(SymmetricGroup(5))'))" > D:\sn\singular-port\test_sage_cli_gap2.log 2>&1
echo CLI_RC=%ERRORLEVEL% >> D:\sn\singular-port\test_sage_cli_gap2.log
