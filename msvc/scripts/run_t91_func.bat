@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === basic GAP features ===
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print(libgap.eval('(1,2,3)*(2,3)')); print(len(libgap.character_table(SymmetricGroup(4)))); print(libgap.eval('Size(SymmetricGroup(5))'))"
echo BASIC=%ERRORLEVEL%
echo === GAP package Gauss ===
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print(libgap.eval('LoadPackage(\"Gauss\")')); print(libgap.eval('GaussianBinomial(5,2,2)'))"
echo GAUSS=%ERRORLEVEL%
echo === permgroup via libgap ===
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; G=SymmetricGroup(6); print(G.order()); print(G.gens())"
echo PERM=%ERRORLEVEL%