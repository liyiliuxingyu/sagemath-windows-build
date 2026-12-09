@echo off
call "D:\sn\singular-port\env_sage_dev.bat" >nul
set "PATH=D:\sn\winports\gap-msvc;%PATH%"
echo === path check ===
if exist "D:\sn\winports\gap-msvc\libgap.dll" (echo LIBGAP_EXISTS) else (echo LIBGAP_MISSING)
if exist "D:\sn\winports\gap-msvc\libgmp-10.dll" (echo GMP_EXISTS) else (echo GMP_MISSING)
echo === full path CDLL ===
"%CONDA_PREFIX%\python.exe" -c "import ctypes; lib=ctypes.CDLL(r'D:\sn\winports\gap-msvc\libgap.dll'); print('loaded')"
echo FULL_RC=%ERRORLEVEL%
echo === PATH grep ===
echo %PATH% | findstr /i "gap-msvc"
echo === dir winports ===
dir /b "D:\sn\winports\gap-msvc" | findstr /i "libgap libgmp"
