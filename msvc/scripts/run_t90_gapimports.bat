@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
echo === import sage.libs.gap.util ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.libs.gap.util; print('util ok', flush=True)"
echo U=%ERRORLEVEL%
echo === import sage.libs.gap.element ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.libs.gap.element; print('element ok', flush=True)"
echo E=%ERRORLEVEL%
echo === import sage.interfaces.gap_workspace ===
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.interfaces.gap_workspace; print('ws ok', flush=True)"
echo W=%ERRORLEVEL%
