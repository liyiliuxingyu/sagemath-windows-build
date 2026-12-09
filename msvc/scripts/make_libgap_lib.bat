@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
lib /nologo /def:"D:\sn\winports\gap\lib\libgap.def" /MACHINE:X64 /OUT:"D:\sn\winports\gap\lib\libgap.lib" > D:\sn\singular-port\libgap_lib.log 2>&1
echo LIB_RC=%ERRORLEVEL% >> D:\sn\singular-port\libgap_lib.log
