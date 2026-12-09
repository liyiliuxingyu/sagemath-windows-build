@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
cd /d D:\sn\sage-10.10
python -m mesonbuild.mesonmain compile -C build/cp312 > D:\sn\singular-port\build_cachefunc3.log 2>&1
echo BUILD3_RC=%ERRORLEVEL% >> D:\sn\singular-port\build_cachefunc3.log
