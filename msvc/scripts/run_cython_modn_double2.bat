@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\sage-10.10\src
"%CONDA_PREFIX%\Scripts\cython.exe" -3 --cplus -X auto_pickle=False -X autotestdict=False -X binding=True -X c_api_binop_methods=True -X cdivision=True -X cpow=True -X embedsignature=True -X fast_getattr=True -X legacy_implicit_noexcept=True -X preliminary_late_includes_cy28=True --embed-positions -I . -I D:\sn\sage-10.10\build\cp312\src -o D:\sn\winports\linbox-modules\matrix_modn_dense_double.cpp sage\matrix\matrix_modn_dense_double.pyx > D:\sn\singular-port\cython_modn_double2.log 2>&1
echo CYTHON_RC=%ERRORLEVEL% >> D:\sn\singular-port\cython_modn_double2.log
type D:\sn\singular-port\cython_modn_double2.log