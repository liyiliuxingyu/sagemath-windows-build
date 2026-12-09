@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\sn\singular-port
cl /nologo /LD /MD /O2 /w sage_gap_shim.c /link /LIBPATH:"D:\sn\winports\gap-msvc" libgap.lib /OUT:sage_gap_shim.dll /IMPLIB:sage_gap_shim.lib > t91_shim_build.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> t91_shim_build.log
copy /Y sage_gap_shim.dll D:\sn\sage-10.10\build\cp312\src\sage\libs\gap\ >nul
echo copied