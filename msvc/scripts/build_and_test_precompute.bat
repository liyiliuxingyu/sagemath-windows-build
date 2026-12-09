@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
python -m mesonbuild.mesonmain compile -C build/cp312 > D:\sn\singular-port\build_cachefunc2.log 2>&1
echo BUILD2_RC=%ERRORLEVEL% >> D:\sn\singular-port\build_cachefunc2.log
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
python -u D:\sn\singular-port\test_precompute.py > D:\sn\singular-port\test_precompute2.log 2>&1
echo PRE2_RC=%ERRORLEVEL% >> D:\sn\singular-port\test_precompute2.log
