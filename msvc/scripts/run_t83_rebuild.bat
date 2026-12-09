@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10
ninja -C build/cp312 "src/sage/libs/singular/singular.cp312-win_amd64.pyd" > D:\sn\singular-port\t83_rebuild.log 2>&1
echo NINJA=%ERRORLEVEL% >> D:\sn\singular-port\t83_rebuild.log
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
python -X faulthandler -c "import sage.all; print('import ok'); K.<x> = FunctionField(GF(2)); R.<Y> = K[]; L.<y> = K.extension(Y^3 + x^3*Y + x); print('field ok'); Q = L.space_of_holomorphic_differentials(); print('holo ok')" > D:\sn\singular-port\t83_test.log 2>&1
echo TEST=%ERRORLEVEL% >> D:\sn\singular-port\t83_test.log
