@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -X importtime -c "import sage.all" > D:\sn\singular-port\import_profile_stdout.log 2> D:\sn\singular-port\import_profile.log
echo PROF_RC=%ERRORLEVEL% >> D:\sn\singular-port\import_profile.log
