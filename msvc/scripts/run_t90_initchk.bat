@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d C:\
"%CONDA_PREFIX%\python.exe" -c "import sage; print(sage.__file__); print(getattr(sage, '_dll_candidates', 'MISSING')); print(hasattr(sage, '_os'))"
echo RC=%ERRORLEVEL%
