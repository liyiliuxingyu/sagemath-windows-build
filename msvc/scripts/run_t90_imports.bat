@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
echo ==== import sage.rings.integer ====
"%CONDA_PREFIX%\python.exe" -c "import sage.rings.integer; print('ok1')"
echo RC1=%ERRORLEVEL%
echo ==== import sage.libs.gap.libgap ====
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.gap.libgap; print('ok2')"
echo RC2=%ERRORLEVEL%
echo ==== import sage.libs.singular.function ====
"%CONDA_PREFIX%\python.exe" -c "import sage.libs.singular.function; print('ok3')"
echo RC3=%ERRORLEVEL%
echo ==== import sage.all ====
"%CONDA_PREFIX%\python.exe" -c "import sage.all; print('ok4')"
echo RC4=%ERRORLEVEL%
