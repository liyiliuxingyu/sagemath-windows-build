@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
echo === full ninja rebuild ===
ninja -C build/cp312 > D:\sn\singular-port\t91_full_ninja.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t91_full_ninja.log
echo === copy kernel dll to gap-dependent module dirs ===
for %%d in ("build\cp312\src\sage\libs\gap" "build\cp312\src\sage\groups" "build\cp312\src\sage\groups\matrix_gps" "build\cp312\src\sage\groups\perm_gps" "build\cp312\src\sage\groups\perm_gps\partn_ref2" "build\cp312\src\sage\matrix" "build\cp312\src\sage\coding\codecan" "build\cp312\src\sage\combinat" "build\cp312\src\sage\combinat\root_system" "build\cp312\src\sage\geometry") do copy /Y "D:\sn\winports\gap-msvc\libgap.dll" "%%~d\libgap.dll" >nul
echo copies done
type D:\sn\singular-port\t91_full_ninja.log | findstr /C:"FAILED" /C:"NINJA=" /C:"Linking target"