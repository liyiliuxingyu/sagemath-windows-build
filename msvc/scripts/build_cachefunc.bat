@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
python -m mesonbuild.mesonmain compile -C build/cp312 > D:\sn\singular-port\build_cachefunc.log 2>&1
echo BUILD_RC=%ERRORLEVEL% >> D:\sn\singular-port\build_cachefunc.log
