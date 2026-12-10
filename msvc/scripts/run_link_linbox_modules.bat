@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
set "ENVLIB=%CONDA_PREFIX%\Library"
set "CYS=%CONDA_PREFIX%\Lib\site-packages\cysignals"
set "LIBS=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-msvc\liblinbox.lib D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\givaro-msvc\givaro.lib"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\linbox-modules
clang-cl /nologo /LD /MD /O2 matrix_modn_dense_float.obj /link /OUT:matrix_modn_dense_float.pyd %LIBS% /LIBPATH:"%CONDA_PREFIX%\libs" /LIBPATH:"%ENVLIB%\lib" /LIBPATH:"%CYS%" python312.lib gmp.lib gmpxx.lib gf2x.lib flint.lib mpfr.lib ntl.lib signals.cp312-win_amd64.lib > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\link_modn_float.log 2>&1
echo LINK_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\link_modn_float.log
clang-cl /nologo /LD /MD /O2 matrix_rational_sparse.obj /link /OUT:matrix_rational_sparse.pyd %LIBS% /LIBPATH:"%CONDA_PREFIX%\libs" /LIBPATH:"%ENVLIB%\lib" /LIBPATH:"%CYS%" python312.lib gmp.lib gmpxx.lib gf2x.lib flint.lib mpfr.lib ntl.lib signals.cp312-win_amd64.lib > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\link_rational_sparse.log 2>&1
echo LINK_RC=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\link_rational_sparse.log
copy /Y matrix_modn_dense_float.pyd "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\sage\matrix\matrix_modn_dense_float.cp312-win_amd64.pyd" >nul
copy /Y matrix_rational_sparse.pyd "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\sage\matrix\matrix_rational_sparse.cp312-win_amd64.pyd" >nul
echo copied