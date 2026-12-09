@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
echo === delete gap-dependent objs ===
powershell -NoProfile -Command "$dirs = @('build\cp312\src\sage\groups','build\cp312\src\sage\groups\matrix_gps','build\cp312\src\sage\groups\perm_gps','build\cp312\src\sage\groups\perm_gps\partn_ref2','build\cp312\src\sage\matrix','build\cp312\src\sage\coding\codecan','build\cp312\src\sage\combinat','build\cp312\src\sage\combinat\root_system','build\cp312\src\sage\geometry'); foreach ($d in $dirs) { Get-ChildItem -Path $d -Recurse -Include *.obj -ErrorAction SilentlyContinue | Remove-Item -Force }"
echo objs deleted
echo === ninja rebuild ===
ninja -C build/cp312 > D:\sn\singular-port\t91_gapdeps_rebuild.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t91_gapdeps_rebuild.log
type D:\sn\singular-port\t91_gapdeps_rebuild.log | findstr /C:"FAILED" /C:"error" /C:"NINJA="
type D:\sn\singular-port\t91_gapdeps_rebuild.log | find /c "Linking target"