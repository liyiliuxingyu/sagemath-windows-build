@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === run 1 ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print(g.libgap.eval('1+1'))"
echo R1=%ERRORLEVEL%
echo === run 2 ===
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print(g.libgap.eval('SymmetricGroup(5)').Size())"
echo R2=%ERRORLEVEL%
echo === sage.all + gap features ===
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print(libgap.eval('(1,2,3)*(2,3)')); print(len(libgap.character_table(SymmetricGroup(4))))"
echo R3=%ERRORLEVEL%
echo === GAP package Gauss load ===
"%CONDA_PREFIX%\python.exe" -c "from sage.all import *; print(libgap.eval('LoadPackage(\"Gauss\") ; IsBound(GaussTest) '))"
echo R4=%ERRORLEVEL%