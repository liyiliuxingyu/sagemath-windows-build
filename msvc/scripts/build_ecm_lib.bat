@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\sn\winports\build\ecm
lib /nologo /OUT:ecm.lib objlib\*.obj > lib.log 2>&1
echo LIB_EXIT=%ERRORLEVEL% >> lib.log
