@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\sn\singular-port
python fflas_assess.py > fflas_assess.log 2>&1
type fflas_assess.log
echo === BLAS in env ===
cmd /c dir /B "%CONDA_PREFIX%\Library\lib" | findstr /I "openblas blas lapack"
echo === givaro-msvc ===
cmd /c dir /B "D:\sn\winports\givaro-msvc"
cmd /c dir /B "D:\sn\winports\givaro-msvc\include" 2>nul