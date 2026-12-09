@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d C:\
"%CONDA_PREFIX%\python.exe" -c "import sage; print(sage._dll_candidates); print(len(sage._dll_dir_handles))"
echo CHK=%ERRORLEVEL%
"%CONDA_PREFIX%\python.exe" -X faulthandler -c "import sage.libs.gap.libgap; print('libgap ok')"
echo IMP_RC=%ERRORLEVEL%
