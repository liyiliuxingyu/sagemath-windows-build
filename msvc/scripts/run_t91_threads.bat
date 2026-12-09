@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
set "DOT_SAGE=D:\sn\winports\sage-tmp-dot"
cd /d D:\sn\sage-10.10
set "OPENBLAS_NUM_THREADS=1"
set "OMP_NUM_THREADS=1"
set "MKL_NUM_THREADS=1"
set "SAGE_NUM_THREADS=1"
echo === 3 imports with single-threaded BLAS ===
for /L %%i in (1,1,3) do (
  "%CONDA_PREFIX%\python.exe" -c "import sage.all; print('sage.all ok')"
  call echo RC=%%ERRORLEVEL%%
)