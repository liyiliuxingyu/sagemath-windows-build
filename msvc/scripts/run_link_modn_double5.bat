@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "ENVLIB=%CONDA_PREFIX%\Library"
set "CYS=%CONDA_PREFIX%\Lib\site-packages\cysignals"
cd /d D:\sn\winports\linbox-modules
clang-cl /nologo /LD /MD /O2 matrix_modn_dense_double.obj /link /OUT:matrix_modn_dense_double.pyd "D:\sn\winports\linbox-msvc\liblinbox.lib" "D:\sn\winports\givaro-msvc\givaro.lib" /LIBPATH:"%CONDA_PREFIX%\libs" /LIBPATH:"%ENVLIB%\lib" /LIBPATH:"%CYS%" python312.lib gmp.lib gmpxx.lib gf2x.lib flint.lib mpfr.lib ntl.lib signals.cp312-win_amd64.lib > D:\sn\singular-port\link_modn_double5.log 2>&1
echo LINK_RC=%ERRORLEVEL% >> D:\sn\singular-port\link_modn_double5.log
type D:\sn\singular-port\link_modn_double5.log | findstr /C:"LNK" /C:"LINK_RC"
if exist matrix_modn_dense_double.pyd dir matrix_modn_dense_double.pyd