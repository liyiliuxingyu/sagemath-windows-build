@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
echo === SAGE_GAP_MEMORY=16m x3 ===
set "SAGE_GAP_MEMORY=16m"
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('ok16', g.libgap.eval('1+1'))"
echo R16a=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('ok16', g.libgap.eval('1+1'))"
echo R16b=%ERRORLEVEL%
echo === SAGE_GAP_MEMORY=64m x3 ===
set "SAGE_GAP_MEMORY=64m"
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('ok64', g.libgap.eval('1+1'))"
echo R64a=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('ok64', g.libgap.eval('1+1'))"
echo R64b=%ERRORLEVEL%
echo === SAGE_GAP_MEMORY=128m x2 ===
set "SAGE_GAP_MEMORY=128m"
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('ok128', g.libgap.eval('1+1'))"
echo R128a=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap as g; print('ok128', g.libgap.eval('1+1'))"
echo R128b=%ERRORLEVEL%