@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
"%CONDA_PREFIX%\python.exe" -c "from sage.libs.gap.saved_workspace import workspace; import os; w, up = workspace(); print('workspace:', w); print('up_to_date:', up); print('exists:', os.path.exists(w))"
echo RC=%ERRORLEVEL%